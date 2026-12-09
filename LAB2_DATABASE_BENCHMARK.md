# Database Benchmark — лабораторная работа №2

Отдельная командная версия задания Database Benchmark: PostgreSQL vs SQLite для трёх участников.

- Папка проекта и исходный архив: [database-benchmark-12](database-benchmark-12/)
- CI: [Lab 2 benchmark workflow](.github/workflows/lab2-benchmark.yml)
- Целевой объём: Q1–Q8, 64 комбинации, 448 измерений.
- Инженерное расширение: Docker Compose + автоматический HTML-отчёт с графиками и планами.

Workflow собирает архив исходников, выполняет тесты и запускает PostgreSQL + SQLite на одном runner. Финальный PDF/HTML, CSV и планы сохраняются как GitHub Actions artifact. ФИО и вклад команды должны быть заполнены по факту.
