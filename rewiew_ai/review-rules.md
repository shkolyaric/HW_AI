# Пример: правила ревью и реестр исключений

Комплект файлов для репозитория: скоупные правила, общий реестр «что бот никогда не комментирует», извлечение правил из несогласий и проверка, что правило действительно применяется. Пути условные, под Kotlin/KMP-проект — замените на свои.

---

## 1. Дерево файлов

```
.claude/
  rules/
    review-contracts.md      # границы и форматы (тир C/D)
    review-money.md          # деньги и учёт (тир D)
    review-tests.md          # требования к тестам (тир B)
    never-flag.md            # реестр исключений, без paths:
CLAUDE.md                    # @AGENTS.md + одна строка «review rules live in .claude/rules/»
.github/
  instructions/
    kotlin.instructions.md   # те же правила для Copilot-ревью (applyTo)
  copilot-instructions.md
.cursor/
  BUGBOT.md                  # и отдельно — для Bugbot
.coderabbit.yaml             # и отдельно — для CodeRabbit
```

Правила **одного и того же содержания** приходится раскладывать по четырём местам, потому что ни один вендор не читает файл соседа. Держите один текстовый эталон (`.claude/rules/`) и раз в квартал прогоняйте сверку остальных копий с ним — расхождение и есть протухание.

## 2. Скоупное правило: `.claude/rules/review-money.md`

```markdown
---
paths:
  - "core/domain/money/**"
  - "features/billing/**"
---

# Ревью денег

- **R-21.** Арифметика сумм только через `Amounts` (`core/domain/money/Amounts.kt:31`).
  `Double`/`Float` в путях денег — blocker. Основание: инцидент 2025-04, округление
  при конвертации, фикс `a1c9f3e`.
- **R-22.** Любая запись в `billing_events` идемпотентна: в PR назвать idempotency key.
  Образец: `features/billing/PayoutWriter.kt:58`.
- **R-23.** Провайдер вызывается вне транзакции БД. Проверить: нет ли `@Transactional`
  над методом, который дергает сеть.

Формат находки: `R-<id>` + `файл:строка` + предложение, что именно сломается в проде.
Наказание за молчание: если правило применимо и не проверено, это тоже находка —
severity minor, «rule R-2x not evaluated».
```

Три свойства, без которых правило не работает (см. лекцию): **проверяемость** (критерий, а не «аккуратно с деньгами»), **привязка к путям**, **эталон в репозитории**. Последняя строка — «не проверено тоже сообщается» — лечает главный режим отказа: правило есть, агент его не применил, снаружи это неотличимо от «всё хорошо».

## 3. Реестр исключений: `.claude/rules/never-flag.md`

Без `paths:` — подмешивается **каждому** ревью-агенту всегда.

```markdown
# Never flag

- `**/gen/**`, `**/build/generated/**` — сгенерированный код, он не пишется руками.
- `vendor/**`, `**/node_modules/**` — чужой код.
- `legacy/reporting/**` — заморожен, миграция отслежена в REQ-07; любые замечания про стиль там
  закрыты решением от 2025-08.
- Блок `kotlinx.sourceSets` в `build.gradle.kts` — форма обязательна по R-12,
  «упростить» не предлагать.
- `**/*IT.kt` без assert — намеренные smoke-тесты, список в `docs/smoke.md`.
```

Это самый дешёвый артефакт из всех: он снижает шум, а шум — единственная причина, по которой ревью бота перестают читать.

## 4. Копия правил для Copilot: `.github/instructions/kotlin.instructions.md`

```markdown
---
applyTo: "**/*.kt,**/*.kts"
---

When reviewing Kotlin in `core/domain/money/**` or `features/billing/**`:
- Reject floating-point money arithmetic; require `Amounts`.
- Require an idempotency key for every write to `billing_events`.
- Require provider network calls outside of DB transactions.
Do not report formatting or naming: `ktlint` enforces those.
```

## 5. Цикл обновления: извлечение правил

Запускать после серии ревью, когда накопились несогласия. Промпт — из занятия 4, здесь в виде файла `.claude/skills/derive-review-rules/SKILL.md`:

```markdown
---
name: derive-review-rules
description: >-
  Turn accumulated review disagreements into candidate rules and an updated
  exception registry. Use after a batch of merged PRs, not mid-review.
---

Input: the last N human review comments, and the bot findings that were
dismissed (both from `gh api` or a pasted file — ask if missing).

Do two things:

1. Candidate rules. Cluster the human comments; a cluster becomes a rule ONLY
   if it appeared at least twice. For each candidate write:
   - rule id and text (one imperative sentence, checkable),
   - `paths:` globs it should apply to,
   - one real file:line in this repo that already follows it (verify it exists),
   - the counter-example that triggered it.
2. Exception registry. Group dismissed findings by the rule they cite; for each
   group state which of these it was: rule is wrong / true nit / model failed to
   apply the rule.

Before proposing anything, read the linter and formatter configs and state what
you read. Anything those enforce is out of scope, with the file named.

Output as a table plus a proposed diff against .claude/rules/. Never edit
.claude/rules/ yourself; a human opens the PR.
```

Последняя строка принципиальна: **дерево правил меняется только через PR** и у него один владелец. Правило, которое агент дописал себе сам, — это способ молча переписать политику ревью.

## 6. Правила из истории фиксов

```text
Look at the last year of commits whose message starts with `fix` and at all
reverted commits (`git log --grep=Revert`).
For each incident: name the defect, state the invariant whose absence allowed
it, give the file glob where it can happen again, and write the test that would
have caught it.
Then rank candidate rules by how many of these incidents they would have
prevented. Anything whose invariant you cannot state in one sentence goes into a
separate list named "we still do not understand this area" — do not turn it into
a rule.
```

## 7. Проверка, что правило применяется

Скрипт-процедура (запускается вручную, раз в квартал, вместе со сверкой эталонов):

```bash
# 1. Взять коммит, который чинил дефект, закрытый правилом R-21
FIX=$(git log -n1 --grep='rounding' --format=%H -- core/domain/money)

# 2. Откатить фикс и заморозить состояние
git revert --no-commit "$FIX"

# 3. Прогнать ревьюера по откатанному дереву
claude -p "Review the current uncommitted changes per .claude/rules/. \
End with the contract block." \
  --allowedTools Read,Grep,Glob,Bash(git diff:*) --permission-mode plan \
  --model sonnet --max-turns 12 | tee /tmp/rule-check.out

# 4. Вернуть всё как было
git revert --abort

# 5. Требование: в выводе есть R-21 и location в файле из отката.
#    Если R-21 нет — правило декоративное: переписать критерий или убрать.
grep -c 'R-21' /tmp/rule-check.out
```

Тот же тест с обратной стороны: прогнать ревью на PR-ловушке (чистка конфига, удаление мёртвой зависимости). Любая находка там — кандидат в реестр исключений, а не «особенность модели».
