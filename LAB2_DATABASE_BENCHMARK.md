# Database Benchmark — лабораторная работа №2

Командная версия задания Database Benchmark: PostgreSQL vs SQLite для трёх участников.

- Проект: [database-benchmark-12](https://github.com/clinch0/DBLab/tree/lab2/team-database-benchmark-12/database-benchmark-12)
- Workflow: [Lab 2 benchmark](https://github.com/clinch0/DBLab/actions/workflows/lab2-benchmark.yml)
- Успешный полный запуск: [GitHub Actions run #48269232970](https://github.com/clinch0/DBLab/actions/runs/48269232970)
- Полный артефакт этого запуска: `parceltrack-database-benchmark-full-results` (CSV, планы, графики, HTML/PDF).

Подтверждённый объём:
- Q1–Q8;
- 64 комбинации;
- 448 измерений без прогрева;
- 64/64 набора результатов сверены между PostgreSQL и SQLite;
- 32 плана выполнения;
- PDF-отчёт на 7 страниц;
- Docker Compose и автоматический HTML-отчёт — инженерное расширение.

Исходный проект находится в `database-benchmark-12/`; workflow восстанавливает его из текстовых частей архива, выполняет тесты и запускает PostgreSQL + файловую SQLite на одном runner.

**Перед передачей преподавателю:** заполнить фактические ФИО и реальный технический вклад каждого участника в `TEAM.md`. Имена и вклад намеренно не выдумывались. Оценка 12 баллов не гарантируется автоматически: окончательное решение зависит от преподавателя и индивидуальной защиты каждого участника.
