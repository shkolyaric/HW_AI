# Занятие 4 — что читать дальше

Ссылки с пояснением, зачем и когда их открывать. Все проверены 26.09.2026; там, где цифра в лекции расходится с тем, что кочует по чужим слайдам, это отмечено отдельно.

---

## 1. Обязательный минимум

⭐ **[Ten Months with Copilot Coding Agent in dotnet/runtime](https://devblogs.microsoft.com/dotnet/ten-months-with-cca-in-dotnet-runtime/)**
Первоисточник всех трёх «сдвинулось» из первой части: 878 PR, 535 смержено (67,9%), 0,6% ревертов, 65,7% **добавленных строк — тестовые файлы** (не «65,7% PR»), фраза *«The bottleneck has moved»* и оценка «at least 30 to 60 minutes per PR». Читать целиком: это редкий случай, где внедрение агента описано по фактам, включая очередь на ревью.

⭐ **[Claude Code: Best practices](https://code.claude.com/docs/en/best-practices)**
Два раздела, на которых держится вся глава про тест-кейсы и главу про верификатор: **«Give Claude a way to verify its work»** и **«Add an adversarial review step»**. Старый адрес `anthropic.com/engineering/claude-code-best-practices` редиректится сюда.

⭐ **[An Empirical Study of Code Review Agents in Pull Requests](https://arxiv.org/abs/2604.03196)** (MSR 2026)
Отсюда числа про ботов: CRA-only **45,20%** смерженных против human-only **68,37%**, **60,2%** закрытых CRA-only PR в диапазоне сигнала 0–30%, **12 из 13** агентов со средным сигналом ниже 60%, и формулировка *«substantial noise in automated review feedback»*. Корпус — 3 109 PR из AIDev. Полезен как образец того, как вообще надо измерять ревью-агента.

**[How the Claude Code team does code review](https://claude.dev/blog/solving-code-review-at-anthropic/)** (Anthropic, 15.10.2026; проверено 17.10.2026)
Первоисточник разделов «Ревью как система слоёв» и «Сходимость», а также двух цитат в «Единице ревью» (PR больше 1 000 строк почти всегда получают находки; «Blast radius sets the bar»): цель «меньше человеческого времени без роста откатов», семь слоёв, тир по изменению, а не по автору, апрув бота ≠ апрув человека, лимит раундов и инциденты как набор для оценки ревьюера. Отсюда числа: 16% → 54% PR с содержательными замечаниями, ~59% повторных находок в коде, который был уже на первом проходе ревью, 65% → 78% прошедших с первого раунда. Открыть, когда проектируете процесс мержа целиком, а не только бота. В лекции идеи пересказаны без привязки к продукту; это отчёт команды о себе, а не независимое измерение.

**[Automated Code Review In Practice](https://arxiv.org/abs/2412.18531)**
Промышленное исследование у Beko: 238 практикующих, 4 335 PR, из них 1 568 отревьюены ботом на базе открытого PR-Agent. **73,8%** комментариев отмечены как Resolved (21,3% — Won't Fix), и при этом среднее время закрытия PR выросло **с 5ч52м до 8ч20м**. Читать, когда нужно обосновать, почему «боту доверяют» ≠ «процесс ускорился». Важно про атрибуцию: это исследование сторонней компании, использовавшей PR-Agent, а не статья Qodo о себе.

---

## 2. Про DORA — с поправкой на искажения

**[DORA 2024 Accelerate State of DevOps](https://dora.dev/research/2024/dora-report/)** · [PDF](https://dora.dev/research/2024/dora-report/2024-dora-accelerate-state-of-devops-report.pdf)
Именно здесь лежат **«1.5% reduction in delivery throughput»** и **«7.2% reduction in delivery stability»** на каждые +25% внедрения GenAI, и те же **39%** недоверяющих. В сторонних пересказах встречается «рост внедрения на 1% → минус 1,5% стабильности» — это искажение: в отчёте шаг +25%, а 1,5% относится к throughput, не к стабильности.

**[Impact of Generative AI in Software Development](https://dora.dev/ai/gen-ai-report/)**
Короткая версия того же анализа, если весь PDF читать некогда. Та же формулировка про 25%/1,5%/7,2%.

**[DORA 2025: State of AI-assisted Software Development](https://dora.dev/dora-report-2025/)** · [PDF](https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf)
Отсюда **«AI's primary role is as an amplifier…»**, база исследования (опрос почти **5 000** специалистов 13.06–21.07.2025 и 100+ часов интервью), расшифровка DORA и «в составе Google Cloud с 2018» (предисловие), **90%** используют ИИ и **61% ни разу не работали с ним в агентном режиме**. Про «до 4× throughput и вдвое меньше нестабильности» — в отчёте и в AI-preview [таких чисел нет](https://dora.dev/research/2024/ai-preview/); они живут только в пересказах, в лекции не используются.

**[DORA AI Capabilities Model](https://dora.dev/ai/capabilities-model/report/)**
Спутник 2025-го отчёта: семь возможностей, три из которых (малые батчи, внутренние платформы, сильная практика версионирования) прямо грузятся агентным циклом. Открыть, когда выбираете, что внедрять в команде первым.

---

## 3. Шум, точность, принятие

**[BitsAI-CR: Automated Code Review via LLM in Practice](https://arxiv.org/abs/2501.15134)**
Внедрение у **ByteDance** (больше 12 тыс. WAU — инженеров, пользующихся ботом за неделю): **75,0%** пиковой точности по ручной разметке выборки и **26,7% Outdated Rate** для Go — доля комментариев, после которых помеченные строки изменили, то есть мера *принятия* (выше — лучше; у людей в той же компании 35–46%). Не путайте направление: это не доля отброшенного. Открыть, когда выбираете метрику принятия для своего бота: формулы точности и Outdated Rate даны в статье явно.

**[Enhancing Code Quality at Scale with AI-Powered Code Reviews](https://devblogs.microsoft.com/engineering-at-microsoft/enhancing-code-quality-at-scale-with-ai-powered-code-reviews/)**
Разбор Microsoft: ~90% PR и 600 тыс. PR в месяц, 10–20% улучшение медианного PCT. Нужен как второй пример «как это выглядит на масштабе», после dotnet-разбора.

**[TestGen-LLM: Automated Test Generation Using LLMs](https://arxiv.org/abs/2402.09171)**
Meta, Instagram/Facebook, тест-а-лоны. Дословно из абстракта: **75%** сгенерированных тестовых **кейсов** собрались, **57%** прошли надёжно, **25%** подняли покрытие; улучшено **11,5%** классов, к которым инструмент применялся; принято в продакшн **73%** рекомендаций. Ключ — механика фильтров «measurable improvement over the original test suite», без которой 73% чтения не выдерживают.

---

## 4. Инструменты авто-ревью: документация под конфигурацию

**[CodeRabbit](https://www.coderabbit.ai/pricing)** · [главная](https://www.coderabbit.ai/)
Публичные numbers для KPI: **«70% acceptance of potential bugs flagged in review»**, **«65%+ acceptance on critical findings»**. В `.coderabbit.yaml` смотреть `reviews.path_instructions` и `instructions.path_instructions` — это то место, куда ложатся скоупные правила.

**[Greptile](https://www.greptile.com/pricing)**
Единственный из списка, кто подаёт в ревью **граф всей кодовой базы**, а не только дифф. Кредитная модель (глубина ревью = 1/3/10 кредитов) удобна, когда надо посчитать стоимость на PR.

**[GitHub Copilot code review](https://docs.github.com/copilot/concepts/agents/code-review)** · [тарификация](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)
Механика правил: `copilot-instructions.md` и `*.instructions.md` с `applyTo`, плюс `AGENTS.md`. В доках прямо названы два effort-уровня и их оценка: **Lite — $0,05–$1**, **Balanced — $0,25–$5** в AI-кредитах (1 кредит = $0,01), плюс минуты Actions. Читать перед тем, как включать авто-ревью на орге.

**[Cursor Bugbot](https://cursor.com/bugbot)**
Отдельный источник правил — `.cursor/BUGBOT.md`; файлы `*.mdc` из `.cursor/rules/` к Bugbot **не применяются**. Effort Levels и метрика «Acceptance rate» в дашборде. Открыть, если в команде и Claude Code, и Cursor: правила придётся дублировать.

**[Codacy AI Reviewer](https://docs.codacy.com/codacy-ai/codacy-ai/)** — custom instructions проекта, явная позиция «не обучаемся на вашем коде».

**[SonarQube AI Code Assurance](https://docs.sonarsource.com/sonarqube-server/2025.1/instance-administration/analysis-functions/ai-code-assurance/quality-gates-for-ai-code)** — отдельный quality gate для AI-кода; полезно, когда уже живёте в Sonar и не хотите второй инструмент.

**[PR-Agent](https://github.com/The-PR-Agent/pr-agent)** (MIT) — open-source база, на которой стоит и бесплатный тариф Qodo, и многие исследования выше. Репозиторий переехал с `qodo-ai/pr-agent`; README маркирует проект как «community-maintained legacy project of Qodo», отдельный от основного продукта.

**[Amazon CodeGuru Reviewer: availability change](https://docs.aws.amazon.com/codeguru/latest/reviewer-ug/codeguru-reviewer-availability-change.html)** — с **7 ноября 2025** нельзя создавать новые ассоциации репозиториев. Читать как аргумент «срок жизни продукта — параметр выбора», а не как новость про AWS.

**[Claude Code: How Claude remembers your project](https://code.claude.com/docs/en/memory)**
Открыть, когда свод правил разрос. Отсюда ориентир «менее 200 строк на файл», оговорка, что `@import` не уменьшает стоимость контекста, поведение `paths:`-правил и вложенных `CLAUDE.md`, раздел «Instructions seem lost after `/compact`» и команда `/doctor prompt-audit`.

**[The Instruction Compliance Ceiling](https://www.agentpatterns.ai/instructions/instruction-compliance-ceiling/)**
Пересказ бенчмарка IFScale: с ростом числа инструкций модели чаще пропускают их, чем исполняют неверно. Это вторичный источник; первичную работу откройте, прежде чем ссылаться на цифры в публичных материалах.

**[Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?](https://arxiv.org/abs/2602.11988)** (ETH Zurich)
Открыть, когда нужно решить, дописывать ли файлы правил автоматически. Файлы, сгенерированные LLM, не улучшали успех задач и поднимали стоимость больше чем на 20%; написанные людьми давали небольшой плюс. Цифры в лекции взяты из пересказов, статью перед цитированием откройте.

**[Agentic Context Engineering](https://arxiv.org/abs/2510.04618)** (ICLR 2026)
Отсюда «brevity bias» и «context collapse» и довод в пользу малых структурных правок вместо перезаписи. Открыть перед тем, как автоматизировать обновление базы правил.

**[Claude Researcher Explains How Agentic Search Performed Better Than RAG](https://officechai.com/ai/claude-researcher-explains-how-agentic-search-performed-better-than-rag-for-code-generation/)** · [разбор спора](https://smartscope.blog/en/ai-development/practices/rag-debate-agentic-search-code-exploration/)
Пересказ слов Бориса Черны об отказе Claude Code от индекса на эмбеддингах; он сам называет оценку «vibes». Для баланса откройте разбор: у Cursor семантический индекс есть, и комбинация поисков у них работала лучше всего. Вторичные источники.

**[STALE: can LLM agents know when their memories are no longer valid](https://themodelwire.com/article/stale-can-llm-agents-know-when-their-memories-are-no-longer-valid-01KR2PZBYZSA85RV2QX6W93V44)**
Пересказ бенчмарка: агенты часто не замечают устаревшую запись, если новый контекст ей прямо не противоречит. Открыть, когда обосновываете, почему обновление базы нужно проводить через человека. Вторичный источник.

---

## 5. Мутации, свойства, покрытие

**[PIT](https://pitest.org/)** (JVM) · [доки](https://pitest.org/quickstart/) — эталон формулировки: «осмысленное выполнение, а не простое прохождение».
**[StrykerJS](https://github.com/stryker-mutator/stryker-js)** (JS/TS) · **[Infection](https://infection.github.io/guide/)** (PHP, метрика Mutation Score Indicator) · **[mutmut](https://mutmut.readthedocs.io/en/latest/)** (Python) · **[cargo-mutants](https://mutants.rs/)** (Rust).
Открывать в тот момент, когда решите мерить тесты чем-то, кроме строк покрытия. Ссылки в лекции на версии (PIT 1.30.0, StrykerJS 10.0.0, Infection 0.32.3) — на момент написания.

**[Hypothesis](https://hypothesis.readthedocs.io/)** (Python) · **[fast-check](https://fast-check.dev/)** (JS/TS) · **[jqwik](https://jqwik.net/)** (JVM).
Три одинаковых по идее генератора counterexample-поиска. Нужны, когда инвариант сформулировать легче, чем пятьдесят примеров.

---

## 6. Практика ревью, на которую лекция ссылается

**[Google's Standard of Code Review](https://google.github.io/eng-practices/review/reviewer/standard.html)**, **[Speed of Code Reviews](https://google.github.io/eng-practices/review/reviewer/speed.html)** и **[Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html)** — отсюда «one business day», рекомендация маленьких изменений и приоритет качества ответа над размером. CL (changelist) — так Google называет то, что на GitHub называется PR.
**[git-worktree(1)](https://git-scm.com/docs/git-worktree)** — `git worktree` как механизм изоляции; подробнее в [занятии 5](../Lesson%205/Lesson%205.md) и его [ссылках](../Lesson%205/lesson-05-references.md).

---

## 7. Файлы этого занятия

**[Lesson 4.md](Lesson%204.md)** — текст лекции.
**[lesson-04-handout.md](lesson-04-handout.md)** — шпаргалка: лестница проверки, риск-тиры, промпты извлечения правил, таблица антипаттернов тестов, восемь решений для своего ревьюера.
**[reviewer-agent.md](reviewer-agent.md)** — субагент-ревьюер с контрактом вывода и парсером; скопировать и адаптировать.
**[review-rules.md](review-rules.md)** — дерево `.claude/rules/`, реестр «never flag», копия правил для Copilot, скрипт проверки «правило действительно применяется».

> Про мои собственные замеры (8 конфигураций, 6 PR, 74 запуска, ±1 находка на прогон, стоимость $0,60–$21,24 за ревью): это внутренний отчёт, публичной ссылки на него нет. Числа приведены в лекции как контекст, а не как цитируемый источник — если переносите их в свой документ, помечайте так же.
