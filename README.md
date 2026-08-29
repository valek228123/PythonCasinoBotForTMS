# PythonBotForTMS

Telegram-бот «Асинхронное Казино» с виртуальным балансом и мини-играми на основе встроенных анимированных эмодзи Telegram (кости, дартс, футбол и др.).

## Возможности

- **Регистрация пользователей** — автоматически при `/start` или вручную через `/register`
- **Управление балансом** — пополнение и вывод виртуальных очков
- **Мини-игры** — ставки на результат анимированных эмодзи:
  - 🎰 Слот-машина
  - 🎲 Кости
  - 🎯 Дартс
  - ⚽️ Футбол
  - 🏀 Баскетбол
  - 🎳 Боулинг
- **История игр** — каждая игра сохраняется в базе данных

## Стек технологий

- [Python](https://www.python.org/) 3.14+
- [aiogram](https://docs.aiogram.dev/) 3.x — асинхронный фреймворк для Telegram Bot API
- [SQLAlchemy](https://www.sqlalchemy.org/) 2.x — ORM
- [aiosqlite](https://github.com/omnilib/aiosqlite) — асинхронный драйвер SQLite
- [uv](https://docs.astral.sh/uv/) — управление зависимостями

## Требования

- Python 3.14 или новее
- [uv](https://docs.astral.sh/uv/getting-started/installation/) (рекомендуется) или pip
- Токен Telegram-бота от [@BotFather](https://t.me/BotFather)

## Установка

1. Клонируйте репозиторий:

```bash
git clone <url-репозитория>
cd PythonBotForTMS
```

2. Установите зависимости:

```bash
uv sync
```

Либо через pip:

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate # Linux / macOS
pip install -e .
```

3. Создайте файл `.env` в корне проекта:

```env
BOT_TOKEN=ваш_токен_от_BotFather
DB_URL=sqlite+aiosqlite:///./casino.db
```

| Переменная  | Описание                                      |
|-------------|-----------------------------------------------|
| `BOT_TOKEN` | Токен бота, полученный у [@BotFather](https://t.me/BotFather) |
| `DB_URL`    | URL подключения к БД в формате SQLAlchemy     |

## Запуск

```bash
uv run python main.py
```

Или с активированным виртуальным окружением:

```bash
python main.py
```

При первом запуске таблицы в базе данных создаются автоматически.

## Команды бота

| Команда     | Описание                          |
|-------------|-----------------------------------|
| `/start`    | Приветствие и главное меню        |
| `/register` | Регистрация в системе             |

Остальные действия выполняются через inline-кнопки: баланс, пополнение, вывод, выбор игры.

## Структура проекта

```
PythonBotForTMS/
├── main.py                 # Точка входа
├── app/
│   ├── config.py           # Конфигурация (токен, URL БД)
│   ├── constants.py        # Константы и перечисления
│   ├── models.py           # SQLAlchemy-модели
│   ├── callbacks/          # Callback-data для inline-кнопок
│   ├── db/
│   │   └── connector.py    # Подключение к БД
│   ├── handlers/           # Обработчики сообщений и callback-запросов
│   ├── keyboards/          # Inline-клавиатуры
│   ├── services/           # Бизнес-логика (баланс, игры, пользователи)
│   ├── states/             # FSM-состояния
│   ├── texts/              # Текстовые шаблоны сообщений
│   └── validation/         # Валидация ввода пользователя
├── pyproject.toml
└── uv.lock
```

## Лицензия

Проект создан в учебных целях.
