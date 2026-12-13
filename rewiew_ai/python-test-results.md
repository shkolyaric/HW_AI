# pytest-postgresql: первый прогон тестов

- Срез: `efa1c772b4624931766b0aa1a5b04fe10e35fd1f`.
- Интерпретатор: встроенный Python Codex 3.12.16, Windows.
- Тесты: `tests/test_retry.py`, отдельный модуль без запуска сервера PostgreSQL.
- Результат: **8 passed in 0.02s**.
- Зависимости установлены в локальный каталог `pytest-postgresql/.test-deps`; pytest 9.2.0, pytest-asyncio 1.5.0. Они не совпадают полностью с зафиксированными dev-версиями проекта; прогон не является воспроизведением CI.
- Предупреждение pytest-asyncio: не задан `asyncio_default_fixture_loop_scope`.
- Мутационный тест и полный набор тестов не запускались.
