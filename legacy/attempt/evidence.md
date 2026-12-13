# Доказательства своей работы — LAB-001

**Дата:** 13.12.2026 (Asia/Krasnoyarsk); reference-cycle записал `2026-12-13T06:18:21.812407+00:00`.

**Окружение:** Windows, Python 3.12.16 из Codex, Docker Engine 29.10.1 / Docker Desktop 4.102.0, PHP 8.4.27; образ `php@sha256:0004512c1cc297759ca0769fdf82c9ffeebd9d4b3f66dcbade54713c3e78bfbe`; контекст `desktop-linux` (в конфигурации указан `colima`). Контейнер запускается с `--network none`. Рабочая копия: `test_diff/attempt`.

**SHA-256 AssemblyStream.php:** исходный учебный start — `0694c8b3308821820a45ed9f5bb9db0db659e7cbb8de3ffb9a5c020c1fde0149`; текущая исправленная копия — `5cac10f54a36e1264db20ef3b75c49912bd688c743fb80a56f06c6bc0187ab2c`. Хеши вычислены при подготовке evidence; исходный относится к выданному start, а не к сохранённому отдельному снимку рабочей копии до изменения.

**Команды:** из корня модуля; `python` ниже обозначает полный путь к Python Codex. Подготовка запустила `demo/prepare_workspace.py test_diff/attempt`. Для Python в PATH добавлен каталог `DockerDesktop/resources/bin`.

```text
python demo/run_cycle.py --context desktop-linux --variant test_diff/attempt --mode baseline
python demo/run_cycle.py --context desktop-linux --variant test_diff/attempt --mode delta
python demo/make_diff.py test_diff/attempt --output test_diff/attempt/diff.patch
python demo/run_cycle.py --context desktop-linux --output test_diff/attempt/reference-cycle.json
```

Первые две команды выполнены до и после правки; вывод сохранён в соответствующие JSON через PowerShell `Tee-Object`. `make_diff.py` выполнен после правки. Reference-cycle запущен отдельно на выданных вариантах.

| Проверка | Ожидается | Фактически | Лог / код возврата |
|---|---|---|---|
| Baseline своей стартовой копии | PASS: payload/hash/позиция/seek | 20971520 байтов, SHA-256 `51a179c6f2c2566e5c15489825fa40d5767ff18abfeb1d031ada8dd8c05d7a25`, позиция 20971520, seek `cDEF` — все равны expected | [baseline-before.json](baseline-before.json), 0 |
| Контролируемая порча payload | FAIL assertions, не сбой среды | FAIL по длине 20968960/20971520, SHA-256 `5f42aa1cdf23f61d771ec61e85991b2443944b0f79151542decce35060ffab44` / `51a179c6f2c2566e5c15489825fa40d5767ff18abfeb1d031ada8dd8c05d7a25`, позиции 20968960/20971520 и seek `DEF`/`cDEF` | [reference-cycle.json](reference-cycle.json), шаг `02_payload_mutation_detected`, 1; ожидание выполнено |
| Delta своей стартовой версии | FAIL размера двух и неравных частей | Только `two_chunks_stat_bytes` 10485760/20971520 и `unequal_chunks_stat_bytes` 3/7 провалены; это нужный RED | [delta-before.json](delta-before.json), 1 |
| Baseline своей правки | PASS | Длина, SHA-256, позиция и seek совпали с теми же expected | [baseline-after.json](baseline-after.json), 0 |
| Delta своей правки | PASS | Равные части 20971520/20971520, неравные 7/7, одиночная 5/5, пустая 0/0; остальные проверки PASS | [delta-after.json](delta-after.json), 0 |

Reference-cycle в целом PASS, exit 0: baseline start PASS, мутант обнаружен, delta start дал ожидаемый RED, выданные solution и upstream прошли delta. Он не заменяет проверки собственной копии. В журнале `immutable_inputs_unchanged=true`: файлы lab не изменились во время reference-cycle; их текущие хеши совпадают с записанными в цикле. Это не доказывает неизменность всех защищённых файлов за весь период работы.

**Мой diff:** [diff.patch](diff.patch), SHA-256 `72372a39ff3dc818a2d2e9f66429502a917c46419c93ab1cff5da8e9dacf1929`. В `stream_stat()` одна строка размера первой части заменена на `'size' => $this->size,`. Diff проверен относительно start и совпадает с текущей рабочей копией.

**Кто и какую revision проверил:** Codex, выполнивший изменение, самостоятельно проверил текущую рабочую копию с указанным итоговым SHA-256 и evidence; независимое review — NOT RUN. Подробности: [review-report.md](review-report.md).

**Находки review / ответы:** существенных расхождений в пределах локального контракта не обнаружено. Отдельные JSON до/после не содержат даты, пути или хеша варианта: их связь с рабочей копией и датой следует из истории команд сеанса, а не самих JSON. Context `desktop-linux` отличается от настроенного `colima`; использован тот же закреплённый digest.

**Возврат своей правки:** адресно отменить только строку по `diff.patch` или создать новую папку из учебного start, не перезаписывая существующие рабочие папки.

**Границы Nextcloud / S3 / CI:** тестировался изолированный учебный класс с TestDoubles. Полный Nextcloud, MOVE, S3, filecache, обычный PUT, CI и производительность — NOT RUN. AC-001/AC-002 и B-001…003 для реальной системы не закрыты; настоящий issue #64029 не исправлялся. Ничего не опубликовано.

**Использование агента:** Codex прочитал правила и спецификации, подготовил отдельную копию, выполнил проверки, изменил одну строку, сохранил diff и результаты, выполнил reference-cycle и самопроверку. Тесты, TestDoubles и эталонные копии не редактировались по истории выполненных действий.

**Итог / незавершённое:** локальный критерий LAB-001 подтверждён в обозначенных пределах; независимое review и перечисленные системные проверки не выполнены.
