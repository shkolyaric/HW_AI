# Замечания CodeRabbit в pytest-postgresql

Источник — публичный [PR #1182](https://github.com/dbfixtures/pytest-postgresql/pull/1182). Выборка демонстрационная, не последние десять отклонений. «Исправлено» ниже означает отметку самого CodeRabbit о коммите или диапазоне коммитов; это не независимая проверка каждого diff. Путь `pytest_postgresql/executor.py` существовал в версии PR; на текущем срезе код расположен в `pytest_postgresql/executors/proc.py`.

| № | Случай | Исход по публичной переписке |
|---|---|---|
| 1 | [Пути с пробелами в unix_socket_directories](https://github.com/dbfixtures/pytest-postgresql/pull/1182#discussion_r2711367036) | Бот отметил исправление в диапазоне `2e6b797`–`7d34c0f`. |
| 2 | [shell=True при остановке pg_ctl](https://github.com/dbfixtures/pytest-postgresql/pull/1182#discussion_r2711367041) | Бот отметил исправление в диапазоне `2e6b797`–`7d34c0f`. |
| 3 | [Ожидание теста не соответствует шаблону команды](https://github.com/dbfixtures/pytest-postgresql/pull/1182#discussion_r2711452690) | Замечание существует; дальнейший исход не установлен. |
| 4 | [Ожидание теста не соответствует кавычкам в unix_socket_directories](https://github.com/dbfixtures/pytest-postgresql/pull/1182#discussion_r2711452703) | Бот отметил исправление `7f1e310`. |
| 5 | [Неиспользуемый аргумент sig](https://github.com/dbfixtures/pytest-postgresql/pull/1182#discussion_r2740052516) | Бот отметил исправление `54140ac`–`e69fcc3`. Правило линтера, не кандидат в LLM-правила. |
| 6 | [Linux-путь pg_ctl в общем шаге Linux и macOS](https://github.com/dbfixtures/pytest-postgresql/pull/1182#discussion_r2793422898) | Замечание существует; дальнейший исход не установлен. |
| 7 | [На Unix тест не имитирует отсутствие os.killpg](https://github.com/dbfixtures/pytest-postgresql/pull/1182#discussion_r2793566567) | Бот отметил исправление `5611d22`. |
| 8 | [wait() после kill() без ограничения времени](https://github.com/dbfixtures/pytest-postgresql/pull/1182#discussion_r2793618969) | Бот отметил исправление `bb03b4b`. |
| 9 | [Windows-проверка не сообщает об отсутствии pg_ctl](https://github.com/dbfixtures/pytest-postgresql/pull/1182#discussion_r2808668005) | Бот отметил исправление `035d295`. |
| 10 | [pg_ctl stop без timeout](https://github.com/dbfixtures/pytest-postgresql/pull/1182#discussion_r3173411805) | Бот отметил исправление в диапазоне `9ccaabd`–`fc14bdc`. |
| 11 | [Предложение закрепить внешние GitHub Actions по SHA](https://github.com/dbfixtures/pytest-postgresql/pull/1182#discussion_r3173411799) | Владелец [попросил отложить изменение](https://github.com/dbfixtures/pytest-postgresql/pull/1182#discussion_r3191264577); бот создал [issue #1331](https://github.com/dbfixtures/pytest-postgresql/issues/1331). Это отсрочка, а не подтверждённое ложное срабатывание. |

## Кандидат правила по повторяющимся случаям

**Ограничивать ожидание дочернего процесса:** при изменении запуска или завершения PostgreSQL процесс не должен бесконечно блокировать очистку; проверить `timeout` и обработку истечения как в основном, так и в аварийном пути. Путь `pytest_postgresql/executors/**`; случаи 8 и 10 из одного PR затрагивают разные операции (`wait` и `pg_ctl stop`), но не являются независимыми инцидентами. Эталон на текущем срезе: `pytest_postgresql/executors/proc.py:391` и проверка `tests/test_windows_compatibility.py:538`. Кандидат на согласование; точечная проверка удаления timeout из исторической версии и результаты ревью описаны в [homework-python.md](homework-python.md).

При принятии решения по Actions отдельно учитывать [решение владельца](https://github.com/dbfixtures/pytest-postgresql/pull/1182#discussion_r3191264577) вынести закрепление SHA в отдельную задачу. Это исключение по рабочему процессу, а не разрешение игнорировать риск без объяснения.
