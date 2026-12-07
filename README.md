# Fleet API

Сервис учёта рейсов и пробега спецтехники. Хранит рейсы в PostgreSQL,
считает итоги по машинам и отдаёт данные через HTTP.

## Требования

- Python 3.12 или новее
- PostgreSQL с базой `fleet` (схема описана в `schema.sql`, если он есть)

## Установка

1. Создать и включить виртуальное окружение:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

2. Установить зависимости:

   ```powershell
   pip install -r requirements.txt
   ```

3. Скопировать `.env.example` в `.env` и указать в нём свой пароль к базе.

## Запуск

Веб-сервис:

```powershell
fastapi dev app/main.py
```

Документация API откроется по адресу http://127.0.0.1:8000/docs

Консольная программа (читает `data/trips.json`):

```powershell
python -m app.cli
```

## Тесты

```powershell
pytest
```

## Структура

- `app/` код приложения (настройки, модели, база, расчёты, сервис)
- `tests/` тесты
- `data/` примеры данных