# Fleet API

Сервис учёта рейсов и пробега спецтехники. Хранит рейсы в PostgreSQL,
считает итоги по машинам и отдаёт данные через HTTP.

## Требования

- Python 3.12 или новее (для запуска без Docker)
- PostgreSQL с базой `fleet` (для запуска без Docker)
- Docker Desktop (для запуска в Docker)

## Установка (без Docker)

1. Создать и включить виртуальное окружение:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

2. Установить зависимости:

   ```powershell
   pip install -r requirements.txt
   ```

3. Скопировать `.env.example` в `.env` и указать свои значения.

## Запуск (без Docker)

Веб-сервис:

```powershell
fastapi dev app/main.py
```

Консольная программа (читает `data/trips.json`):

```powershell
python -m app.cli
```

## Запуск в Docker

Docker поднимает сразу сервис и базу данных, таблицы и тестовые данные
создаются автоматически (файл `db/init.sql`).

1. Скопировать `.env.example` в `.env` и задать значение `POSTGRES_PASSWORD`
   (пароль для базы в контейнере, в Git он не попадает).
2. Запустить:

   ```powershell
   docker compose up --build
   ```

3. Открыть документацию: http://127.0.0.1:8000/docs

Остановить: `Ctrl+C`, затем `docker compose down`.
Данные базы хранятся в томе Docker и сохраняются между запусками.
Команда `docker compose down -v` удаляет данные безвозвратно.

База в контейнере доступна с компьютера на порту 5433
(пользователь `postgres`, база `fleet`).

## Тесты

```powershell
pytest
```

## Структура

- `app/` код приложения (настройки, модели, база, расчёты, сервис)
- `tests/` тесты
- `data/` примеры данных
- `db/init.sql` схема и тестовые данные для базы в Docker
- `Dockerfile`, `compose.yaml` сборка и запуск в Docker