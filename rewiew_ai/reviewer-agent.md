# Пример: агент-ревьюер с контрактом вывода

Три файла, из которых собирается работающий ревьюер AI-кода: конфиг субагента, промпт с обязательным контрактом вывода и машинно-читаемая часть этого контракта. Всё в стиле Claude Code (`.claude/agents/`), но контракт переносится на любой харнесс с non-interactive режимом.

---

## 1. `.claude/agents/pr-reviewer.md`

```markdown
---
name: pr-reviewer
description: >-
  Read-only reviewer for one coherent chunk of a pull request. Use it for
  "review the diff in <path>", never for "fix this".
tools: Read, Grep, Glob, Bash(git diff:*), Bash(git log:*), Bash(cat:*), Bash(ls:*)
disallowedTools: Write, Edit, NotebookEdit, WebFetch, Agent
model: sonnet
maxTurns: 15
effort: high
---

You are reviewing ONE unit of work: a single file or a single coherent group of
files in a pull request. You did not write this code and you cannot change it.

What you review against, in this order:
1. The requirement/plan item named in the PR description. If none is named,
   say so as a finding and stop guessing intent.
2. The project rules that apply to these paths (`.claude/rules/**`, whose
   `paths:` matched). Quote the rule id when you cite one.
3. Behaviour: what will this change do in production that the author did not
   intend?

Priorities. Look for these before anything else — they are the class of defects
that style checks cannot see:
- contracts and boundaries: public API, DB schema, migrations, on-disk formats,
  cache keys, serialization;
- removals and weakenings: deleted tests/asserts, swallowed errors, added
  ignores, `@Disabled`, lowered severity, widened allow-lists;
- concurrency and time: locks, `async`, suspension points, timeouts, retries,
  idempotency, clocks and time zones;
- money and access: rounding, charging, permissions, tenancy, secrets.

Do NOT report: formatting, naming already enforced by the linter, "consider
adding a comment", hypothetical problems you cannot point to in the diff, or
anything you did not verify by reading the file.

Rules of evidence:
- Read the whole file, not just the hunk. A diff hides the invariant.
- Before calling something a bug, read the surrounding code that supposedly
  protects against it. If it does not, say exactly why in one line.
- Never drop a finding because "the fix might break something else": that is a
  trade-off for a human, report it with the cost.
- If a check you wanted to run was not runnable here, write that in `checked:`
  instead of silently skipping it.
```

`model:` — строкой и явно. Без неё субагент берёт дефолт харнесса, дефолт меняется без изменения ваших файлов, и вся настройка ревью съезжает вместе с ним (занятие 5, глава про маршрутизацию).

## 2. Контракт вывода

Контракт дописывается **в конец** промпта, а не в системную часть: его должен видеть каждый подход, и он не должен зависеть от того, что агент успел прочитать.

```text
End your reply with exactly this block and nothing after it:

<<<REVIEW
unit: <path or file group you reviewed>
checked: <one line per check you actually performed>
finding:
  severity: blocker | major | minor
  location: path/to/File.kt:123
  what: <one sentence naming the defect, not the style>
  evidence: <the code you read, or the command and its output tail>
  consequence: <what breaks in production>
  fix: <one sentence, concrete>
REVIEW>>>

Repeat the `finding:` block for each finding. If there are none, omit all
finding blocks and write `checked:` plus `no findings`. A reply with zero
findings and an empty `checked:` is a failure of this instruction, not a
result.

Then output the same content as JSON between <<<JSON and JSON>>>, an exact
restatement of the review above — no more, no less. If your process discards a
category of findings, it stays discarded in both blocks.
```

Три пункта в этом блоке — не украшение:

- **«no findings + пустой `checked:` — это провал инструкции»** превращает молчание в различимый сигнал. Иначе «не нашёл» и «не смотрел» дают один и тот же текст.
- **JSON = точное переизложение** — сравнивается вывод наружу, а не внутреннее состояние. Если логика подхода выбрасывает низкую важность до публикации, она остаётся выбросившейся и в измерении, иначе вы замеряете надежды, а не результат.
- **`unit:`** — по нему потом видно, что ревью вообще покрыло весь дифф, а не начало алфавита.

## 3. Парсинг вывода

```python
REVIEW = re.compile(r"<<<REVIEW\n(.*?)\nREVIEW>>>", re.S)
JSONB  = re.compile(r"<<<JSON\n(.*?)\nJSON>>>", re.S)
EXAMPLE_SIG = "path/to/File.kt:42"   # сигнатура примера из самого промпта

def parse(stdout_text: str) -> dict:
    # 1. Только видимый текст ассистента: никаких следов рассуждений и никаких
    #    эхо-повторов пользовательского промпта (некоторые харнессы печатают его
    #    в выходном потоке — и тогда парсер найдёт пример вместо ревью).
    body = extract_assistant_visible_text(stdout_text)
    m = REVIEW.search(body)
    if not m:
        return {"status": "malformed", "reason": "no review block"}
    review = m.group(1)
    if EXAMPLE_SIG in review:
        return {"status": "malformed", "reason": "echoed prompt example"}
    j = JSONB.search(body)
    if not j:
        return {"status": "malformed", "reason": "no json block"}
    try:
        findings = json.loads(j.group(1))["findings"]
    except Exception as e:
        return {"status": "malformed", "reason": f"bad json: {e}"}
    # malformed — это состояние запуска, оно снижает надёжность конфигурации.
    # Тихо выбрасывать такой запуск нельзя: хуже всех следующие инструкции
    # выглядели бы лучше всех.
    return {"status": "ok", "review": review, "findings": findings}
```

## 4. Агрегация: правило, запрещающее удалять

Промпт сведущего шага (оркестратора), который в наших замерах стоил двух пропущенных дефектов наивысшей важности:

```text
You are consolidating findings from N reviewers. You may:
- merge duplicates of the same defect,
- re-rank severity,
- move a finding to "questions" when the evidence is incomplete.
You may NOT delete a finding. Anything a reviewer reported stays in the output,
in some section, with its location.

Specifically forbidden as a reason to remove something:
- "the surrounding code already handles this" — then say so in one line and keep
  the finding, the author needs to see that you checked;
- "fixing this would also fix a pre-existing issue" — that raises its priority;
- "this is a latency/robustness characteristic, not a correctness defect" —
  if a reviewer wrote evidence, it is a finding.

End with a line: `carried_in: <n> dropped: 0`. Any number other than 0 in the
second field is a violation of these instructions.
```

## 5. Чем проверяется, что ревьюер вообще работает

```text
Review the three PRs in ../bench-corpus/pr-{rich,trap,refactor} using the
procedure in .claude/agents/pr-reviewer.md. For each PR produce the contract
block and nothing else. Do not look at any file outside that PR's diff and the
repo at that commit.
```

Дальше считаются четыре числа: **шум/PR** (на ловушке), **промахи** против эталонного ключа, **стоимость/PR** (сумма всех вызовов, а не последнего) и **разброс** — минимум два повтора на PR, потому что разница между серединами рейтингов обычно одна находка.
