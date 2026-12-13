**Ревью AI-кода: шпаргалка и промпты**

Материалы к занятию 4. Читать не подряд: это то, что держат под рукой во время ревью. Промпты на английском — копируйте как есть, адаптируя имена путей и команд под свой проект.

---

## 01 · Лестница проверки

```
   5    человек: читает поведение, а не синтаксис
   4    независимая ревью-проверка (второй агент, другая модель, свежий контекст)
   3    тесты, которые писал не тот, кто писал код
   2    спецификация/план как эталон + сверка с ним
   1    сборка, типы, линтер, формат, CI
```

Уровни 1–2 агент обязан проходить сам. Уровни 3–4 — то, что автоматизируется и требует от PR. Уровень 5 — ваш личный ресурс, и вся механика ниже нужна затем, чтобы до него доходило меньше изменений.

> **Доверие — свойство связки, а не модели.** «Доверять Claude» ничего не значит; значит число независимых сигналов за изменением.

---

## 02 · Риск-тиры: язык, которым договариваются о доверии

| Тир | Примеры | Кто проверяет | Порог мержа |
| --- | --- | --- | --- |
| **A. Механика** | формат, переименования, мёртвый код, обновления зависимостей без смены поведения, сиды документации | агенты + CI | зелёный CI + авто-ревью без находок |
| **B. Локальная логика** | правка одного модуля с сохранением контракта, приватные хелперы, тесты | бот + один человек обзорно | тесты проходят, diff читается за 10 минут |
| **C. Контракт и границы** | публичный API, схема БД, миграции, форматы на диске, внешние интеграции | человек обязателен | человек + проверенная тестом обратная совместимость |
| **D. Деньги, доступы, параллелизм** | биллинг, авторизация, кэши, конкурентный доступ, идемпотентность | два независимых ревью | человек + доказательство (тест/прогон) |

Тир заявляет **автор PR**, а не ревьюер. Это единственная строка шаблона, требующая суждения, — и она же определяет, кто дальше читает.

---

## 03 · Что смотреть самому: конечный список триггеров

Есть в диффе → читает человек, и в первую очередь:

- **Контракты и границы:** публичный API, схема БД, миграции, форматы файлов и протоколов, кэш-ключи, сериализация.
- **Удаления и ослабления:** удалённый тест, удалённая проверка, `try/catch`, проглотивший ошибку, добавленный `ignore`, `@Disabled`, allow-list, пониженный `severity`.
- **Конфигурация и доступ:** секреты, права, роли, политики, CORS, переменные окружения, CI-файлы.
- **Параллелизм и время:** блокировки, `async`, таймауты, ретраи, идемпотентность, часы и таймзоны.
- **Деньги и учёт:** тарификация, округления, списания, проводки.
- **Отклонение от плана:** файлы, которых не было в плане. Самый обесценивающий сигнал — агент решал задачу, которую вы не ставили.

Обычно можно не читать: чистые переименования, механические миграции на новый API, добавление тестов без правки продакшна, документация без изменения поведения, удаление мёртвого кода.

---

## 04 · Набор доказательств вместо описания

```markdown
## Requirement
REQ-14 (spec section 3.2). One PR = one plan item.

## Verified
- `make test-unit` → 412 passed, 0 failed
  ```
  ok  features/billing/InvoiceTest - computes total with discount
  ```
- `curl -s localhost:8080/invoices/42` → body before/after attached

## Not done, on purpose
- Retry on the payment provider call: out of scope for REQ-14.

## Files changed outside the plan
- `core/config/Clock.kt` — injected a clock for the regression test.

## Risk tier
C — changes the invoice response contract.
```

Первые четыре блока проверяются автоматом (шаблон PR + Danger/проверка в Actions). Пятый — нет.

> **Требуйте трассу, а не только вывод.** «Проблем не найдено» и «агент сам себя отговорил» снаружи неразличимы: видно только по логам — какие проверки запускались, какие упали, что было отброшено при агрегации.

### Ревью как система слоёв (по опыту Anthropic)

Цель: **меньше человеческого времени на ревью при неизменной доле откатов и инцидентов**. Сокращаем апрувы людей на PR (медиана и p95), их комментарии и время, которое PR ждёт человека. Откаты и инциденты — guardrail: без них «сократили ревью» неотличимо от «перестали ревьюить».

| # | Слой | Что в нём |
| --- | --- | --- |
| 1 | Проверка до PR | агент показывает вывод тестов/сборки/линтера; дифф смотрит второй агент в свежем контексте |
| 2 | AI-ревью каждого PR | параллельные искатели + верификаторы голосуют по каждой находке; стиль отбрасывается до публикации |
| 3 | Ревью безопасности | отдельный проход; открытая находка блокирует мерж до исправления или закрытия с причиной |
| 4 | Обязательный CI | линтер, типы, тесты, сборка; в шаблоне PR — «как проверено» и «как откатить» |
| 5 | Апрув по риску | тир — по изменению, а не по автору: низкий — 0 людей, средний — 1, высокий — 2 |
| 6 | Merge queue, флаги, этапный релиз | перепроверка на актуальной main; новое — за флагом, сначала для своих |
| 7 | Обнаружение и откат | флаг выключается без деплоя; разбор инцидента: «какой слой должен был поймать» |

Правила апрува:

- апрув бота ≠ апрув человека; бот публикует находки, а не одобрения;
- человек, который вёл агента, — один из обязательных ревьюеров;
- апрув привязан к коммиту: новый коммит — новый апрув;
- каждая находка закрывается: исправлена или отклонена с причиной;
- метки находок: важное / придирка / **существовало до PR** — старые баги не блокируют чужое изменение.

### Сходимость: лимит раундов

Агент чинит → бот находит новое → агент чинит… Один PR в отчёте Anthropic прошёл 50+ раундов, и ~59% повторных находок были в коде, который бот видел уже на первом проходе. Что помогло: **лимит в 3 раунда** (дальше — пересмотреть подход), **ревью только дельты**, **класс дефекта вместо экземпляра**, **без повторов**, **старый код — ночным прогоном отдельно**. Итог у них: прошли с первого раунда 65% → 78%, пять раундов и больше 8,9% → 1,5%.

```text
This is review round {N} of this PR. The previous round ended at commit
{SHA}. Review ONLY the changes since {SHA}.

- Do not repeat findings that were already fixed or dismissed with a
  reason; the list is below.
- Label every finding: important | nit | pre-existing. A finding is
  pre-existing if the defective line exists at {BASE_SHA}; report it,
  but it does not block this PR.
- If a finding is one instance of a defect class, name the class and list
  every location in the diff where it occurs.
- If N > 3, add one sentence on whether the approach itself should be
  reconsidered instead of patched again.
```

> **Инцидент → тест для ревьюера.** PR, приведшие к инцидентам, вместе с фиксами — в набор для оценки; прогон ежедневно; изменение ревьюера остаётся, только если счёт вырос.

---

## 05 · Где живут правила ревью

| Инструмент | Файл | Привязка к путям | Ловушка |
| --- | --- | --- | --- |
| Copilot code review | `.github/copilot-instructions.md`, `.github/instructions/*.instructions.md` | `applyTo: "**/*.kt"` | правила берутся из **head-ветки PR**, а не из базы |
| CodeRabbit | `.coderabbit.yaml` | `reviews.path_instructions` | learnings живут в их базе, а не в git |
| Cursor Bugbot | `.cursor/BUGBOT.md` | размещение в дереве | `*.mdc` из `.cursor/rules/` к Bugbot **не применяются** |
| Свои агенты (Claude Code) | `.claude/rules/*.md`, `CLAUDE.md`, скилл | `paths:` во frontmatter | после компакции правило с `paths:` выпадает из контекста, пока агент снова не прочитает подходящий файл |

```markdown
---
paths:
  - "features/billing/**"
  - "core/domain/money/**"
---
# Billing review rules

- Money arithmetic uses `BigDecimal` with explicit rounding mode. Never `Double`.
  Reference: `core/domain/money/Amounts.kt:31`.
- Every state change in `features/billing/**` must be idempotent w.r.t. provider
  retries; name the idempotency key in the PR description.
```

Три свойства работающего правила: **проверяемо**, **привязано к путям**, **содержит эталон** (`файл:строка`, а не абстракция). Не должно быть: того, что обеспечивает линтер; того, что агент выводит из кода сам; морали без критерия; запрета без альтернативы.

---

## 06 · Промпт: извлечь правила из несогласий

```text
Below are the last N human review comments and the bot findings that
were dismissed. Do two things.

1. New rules: cluster the human comments. A cluster becomes a rule ONLY
   if it appeared at least twice. For each candidate: the rule text,
   the paths it should apply to (globs), one real file that already
   follows it, and the counter-example that triggered it.
2. Exception registry: list the dismissed findings grouped by the rule
   they cite. For each group say whether the rule is wrong, the finding
   was a true nit, or the model failed to apply the rule.

Do not propose rules that a linter or formatter already enforces —
check the config first and say what you checked.
```

## 07 · Промпт: правила из истории фиксов

```text
From the last year of `fix`-commits and reverted commits, build a list
of review rules with proven cost. For each: the defect that happened,
the invariant whose absence allowed it, the file glob where it can
happen again, and a test that would have caught it.
Rank by "how many incidents would this have prevented". Anything whose
invariant you cannot state in one sentence goes to the "we still do not
understand this area" list, not to the rules.
```

Второй абзац важнее первого: гарантия (invariant в промпте), которая не формулируется в одно предложение, — это не правило, а место без модели системы.

## 08 · Реестр исключений

Держите **один общий файл**, который подмешивается всем ревью-агентам, а не распыляется по правилам:

```markdown
# Never flag (exception registry)
- `**/gen/**`, `**/build/generated/**` — generated sources.
- `vendor/**`, `**/node_modules/**` — third-party.
- `legacy/reporting/**` — frozen module, migration tracked in REQ-07.
- Coverage config block in `build.gradle.kts` — required shape, see rule R-12.
```

Правило без реестра шумит; шум убивает внедрение за неделю.

## 09 · Как проверить, что правило работает

Найти в истории дефект, который правило должно ловить → **откатить фикс** → прогнать ревью → правило должно сработать. Не среагировало — декорация. Обратная проверка: на чистом PR правило обязано молчать.

### Если свод разросся: куда переносить правила

| Правило | Куда |
| --- | --- |
| Нарушение дорого (секреты, миграции, генерируемые файлы, деньги) | хук `PreToolUse` или CI — выполняется всегда |
| Нужно всегда и коротко (команды, ловушки) | корневой `CLAUDE.md` / `AGENTS.md`, до 150–200 строк |
| Относится к части кода | `.claude/rules/*.md` с `paths:`, вложенный `CLAUDE.md`, `.mdc` с `globs` |
| Процедура, нужная изредка | навык (`SKILL.md`) |
| Проверяется механически | линтер, тест |

- `@import` контекст **не экономит**: подключённый файл грузится целиком.
- Корневой `CLAUDE.md` после `/compact` перечитывается с диска; `paths:`-правила — только когда агент снова прочитает подходящий файл. Правило «в любой момент» держите в корне или в хуке.
- Рядом с каждым правилом пишите, какую ошибку оно предотвращает. Не можете назвать — удаляйте.
- Раз в квартал и при смене модели: `/doctor prompt-audit`.

### RAG и пополнение базы после сессии

| Вопрос | Ответ |
| --- | --- |
| RAG для правил проекта | не нужен: правила нужны почти всегда и их мало; структура репозитория отбирает лучше эмбеддингов |
| Когда RAG оправдан | большой корпус (тикеты, инциденты, ADR, документация), нужна малая часть; подключать как инструмент, а не автоподмешивание |
| Память после сессии | агент **предлагает**, человек принимает через PR; без автозаписи |
| Формат хранения | markdown в git, малыми диффами, а не перезаписью файла |

Промпт в конце сессии:

```text
Review this session. List every point where I corrected you, you guessed
wrong, or you had to discover something the hard way. For each one write:
the single-line rule, the mistake it prevents, and the right place for it
(root file, path-scoped rule, hook or lint). Skip anything that happened
only once and anything you cannot tie to a concrete mistake.
Output a small diff for review. Do not edit any file yourself.
```

Принимайте правило, только если ошибка повторилась хотя бы дважды. Всё, что агент записал сам из вывода инструментов или файлов репозитория, считайте недоверенным вводом.

---

## 10 · Тест-кейсы из спецификации

```text
From this spec section, derive test cases. Do not read the implementation.
For each case output one row:

| id | requirement ref | given | when | then | kind |

`kind` is one of: happy | boundary | invalid-input | empty-state |
concurrency | failure-of-dependency | regression-of-a-named-past-bug.

Rules:
- Every row must name the requirement it covers. A row without a
  requirement reference is a guess about intent — drop it.
- Cover every numeric limit, every optional field and every error branch
  with at least one boundary or invalid-input row.
- Then list requirements that have NO case, and requirements whose
  wording is too vague to test — that list is the real output.
```

## 11 · Мутации: единственный счёт, который нельзя обмануть ассертом

| Экосистема | Инструмент | Запуск (проверьте под свой сборщик) |
| --- | --- | --- |
| JVM | PIT | плагин Maven/Gradle, `mvn pitest:mutationCoverage` |
| JS/TS | StrykerJS | `npx stryker run` |
| Python | mutmut | `mutmut run` / `mutmut results` |
| Rust | cargo-mutants | `cargo mutants` |
| PHP | Infection | `vendor/bin/infection --min-msi=80` |

Цикл, в котором агент полезен:

```text
These are the surviving mutants in module `core/domain/money`
(file:line, mutation, original code). Write tests that kill exactly
these mutants. You may modify only files under `src/test/**`; touching
production code or the mutation config is forbidden. For each test,
state which mutant it kills and paste the run output.
```

Отличие от «напиши тесты для этого файла»: цель проверяется **вне вывода агента**.

## 12 · Property-based: просить инварианты, а не оракулов

```text
List the properties that must hold for ANY input to this function:
ordering, multiset-equality, idempotence, round-trip, bounds, error
behavior. One sentence each, no examples. Then mark which of them you
cannot state confidently — that list is a spec defect, not a test gap.
```

Инструменты: Hypothesis (Python), fast-check (JS/TS), jqwik (JVM). Антипаттерн: ожидаемое значение вычисляется той же логикой, что и тестируемый код — тест тавтологичен.

## 13 · Что агент в тестах ломает чаще всего

| Антипаттерн | Как выглядит | Чем выключается |
| --- | --- | --- |
| Тавтология | ассерт к значению, положенному в мок самим тестом | правило: измените код — тест обязан упасть |
| Подгонка под дефект | упавший тест «починили», код не тронут | разделение ролей: тестировщик не правит продакшн |
| Удаление неудобного теста | `skip`, `@Disabled`, flaky-игнор | правка тестов без правки кода требует обоснования в CI |
| Flaky через `sleep` | фиксированная задержка вместо ожидания | запрет в правилах + синтетические часы |
| Snapshot-оракул | первый снимок объявлен истиной | снапшоты читает человек, обновление — отдельным PR |
| Тест на реализацию | повторяет внутренний метод | имя теста формулирует требование |

**Гейты принятия сгенерированных тестов** (по схеме Meta TestGen-LLM): собралось и запустилось → прошло многократно → дало измеримое улучшение (новый убитый мутант или ранее не покрытая ветка). «CI зелёный» — не гейт.

---

## 14 · Свой ревьюер: восемь решений

1. **Состав ревьюера.** Агент на правило или группу правил, плюс агент без правил, который просто ищет баги, и при необходимости агент по безопасности.
2. **Контракт вывода** — фиксированный формат + JSON-переизложение «ни больше, ни меньше».
3. **Агрегация: понижать можно, удалять нельзя.**
4. **У любого лимита — ключ сортировки** (размер диффа, риск путей). Алфавит = отсутствие приоритета.
5. **Правила не целиком в промпте:** `paths:`-маршрутизация; пустая маршрутизация помечается флагом, иначе подход тихо становится контролем «без правил».
6. **Чистый `git status`** в worktree ревьюера — иначе агент отревьюит вашу обвязку.
7. **Корпус с ловушками** (PR, где нечего находить) — только они измеряют шум.
8. **Фиксировать модель** строкой в конфиге, а не дефолтом харнесса.

Блок контракта, который добавляют в конец промпта:

```text
End your reply with exactly this block, nothing after it:

<<<REVIEW
severity: blocker | major | minor
location: path/to/File.kt:123
finding: <one sentence, the defect, not the style>
evidence: <the line(s) you read / the command you ran and its output>
suggested fix: <one sentence>
REVIEW>>>

If you found nothing, write "No issues found" and then list what you
actually checked, one line each. Do not invent findings to fill the block.
```

## 15 · Что мерить в своём ревьюере

| Метрика | Как считать | Почему |
| --- | --- | --- |
| Шум на ревью | бесполезные находки на PR | решает, будут ли бота читать |
| Промах | дефекты из эталонного ключа, которые не нашли | единственное, что попадает в прод |
| Время до решения | «готово» → «смержено/отклонено» | метрика процесса, не модели |
| Раундов до прохождения | ревью → исправление, пока не пройдёт | ловит бота, который не сходится |
| Стоимость на дефект | счёт / число найденного | сравнивает подходы честно |

Ограничения, которые надо знать до того, как поверить таблице: **разброс от запуска к запуску ≈ ±1 находка на PR** (середину рейтинга не отделить от повторной выборки), **один корпус отвечает на один вопрос** (полноте нужны дефекты, точности — чистые входы), и **отношение, знаменателем которого управляет сам испытуемый, выигрывается молчанием** — отсюда сглаживание и обязательный контроль «без правил».

---

## 16 · Команды-шпаргалка

```bash
# история дефектов как источник правил
git log --grep='^fix' --since='1 year' --name-only
git log --grep='Revert' --oneline

# откатить фикс и проверить правило
git revert --no-commit <fix-sha> && <запустить ревью> && git revert --abort

# выжившие мутанты как задача для агента
<мутационный инструмент> --reporters=xml && open build/reports/mutation/*.xml

# параллельные прогоны ревьюера без взаимного влияния
git worktree add -b review/pr-142 ../wt-142 origin/main
```

---

## 17 · Домашнее задание

1. Таблица риск-тиров (A/B/C/D) по реальным путям вашего репозитория, с хотя бы одним путём, где человек обязателен всегда. Проверьте, что она выражается в CODEOWNERS и в правилах бота.
2. 20 отклонённых замечаний бота (или 20 своих правок после чужого ревью) → промпт из §06. Каждому правилу — пути и файл-эталон. Одно правило проверить способом §09.
3. Мутационный счётчик по одному модулю → выжившие мутанты агенту (§11) → пересчёт и разница.
4. Минимальный ревьюер по списку §14, прогон на трёх PR (богатый / ловушка / рефакторинг). Принести шум/PR и стоимость/PR.

---

Ссылки и источники — в [lesson-04-references.md](lesson-04-references.md). Готовые файлы — [reviewer-agent.md](reviewer-agent.md) (агент + контракт вывода) и [review-rules.md](review-rules.md) (правила + реестр исключений).
