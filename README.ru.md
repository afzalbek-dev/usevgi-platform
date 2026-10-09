# ❤️ USevgi Platform — Масштабируемая Платформа Знакомств и Социального Взаимодействия

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688.svg?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Pydantic v2](https://img.shields.io/badge/Pydantic-v2.10+-e92063.svg)](https://docs.pydantic.dev/)
[![SQLite / aiosqlite](https://img.shields.io/badge/Database-aiosqlite-003B57.svg?logo=sqlite&logoColor=white)](https://sqlite.org)
[![Tests Passing](https://img.shields.io/badge/tests-24%2F24%20passed-brightgreen.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**USevgi Platform** — асинхронный бэкенд на Python и FastAPI, модернизированный из монолитной Laravel/PHP архитектуры. Включает алгоритмический матчинг совместимости (индекс сходства Жаккара + геодистанция Хаверсина), свайпы и взаимные совпадения (Matches), обмен сообщениями, 24-часовые исчезающие Stories, виртуальный кошелек с подарками и инструменты модерации безопасности.

> 🌐 Документация на других языках: [O'zbekcha (README.md)](README.md) | [English (README.en.md)](README.en.md)

---

## 🌟 Основные Возможности

- **🎯 Алгоритмический Матчинг и Совместимость:**
  - Оценка общих интересов через коэффициент сходства Жаккара (Jaccard Index).
  - Вычисление физического расстояния по формуле Хаверсина (в километрах).
  - Фильтрация по полу и предпочтениям с расчетом рейтинга совместимости от 15% до 99%.

- **💞 Свайпы и Взаимные Совпадения (Matches):**
  - Действия: `like`, `pass`, `superlike`.
  - Автоматическое создание записи `Match` при взаимной симпатии пользователей.
  - Исключение из ленты уже просмотренных и заблокированных профилей.

- **💬 Сообщения и Чат (Messaging):**
  - Прямой диалог между совпавшими пользователями (текст, фото, голосовые заметки).
  - Отметка о прочтении сообщений (`is_read`).
  - Мгновенная блокировка отправки сообщений при блокировке собеседника.

- **📸 24-Часовые Истории (Stories):**
  - Публикация фото- и видеоисторий с автоматическим истечением срока через 24 часа.
  - Счетчик просмотров и описания.

- **🎁 Виртуальный Кошелек и Подарки (Wallet & Gifts):**
  - Внутренний баланс монет (Coins).
  - Отправка анимированных подарков (Розы, Сердца, Шоколад, Бриллианты) со списанием и начислением монет.
  - Поддержка VIP / Premium статусов.

- **🛡️ Безопасность и Модерация (Safety & Moderation):**
  - Строгая проверка возраста (регистрация строго 18+).
  - Блокировка пользователей в 1 клик с деактивацией общих совпадений.
  - Подача жалоб модераторам на спам и недопустимое поведение.

- **📈 Аналитика Сообщества (Analytics):**
  - Статистика в реальном времени: активные пользователи, верифицированные аккаунты, совпадения, отправленные сообщения и подарки.

---

## 🏗 Архитектура и Структура Файлов

```
usevgi-platform/
├── src/usevgi/
│   ├── api/
│   │   ├── dependencies.py         # Внедрение зависимостей FastAPI
│   │   ├── routes_profiles.py      # Управление профилями пользователей
│   │   ├── routes_discovery.py     # Лента поиска кандидатов и свайпы
│   │   ├── routes_matches.py       # Список взаимных совпадений
│   │   ├── routes_messages.py      # Диалоги и история сообщений
│   │   ├── routes_stories.py       # 24-часовые истории (Stories)
│   │   ├── routes_wallet.py        # Монеты и виртуальные подарки
│   │   ├── routes_safety.py        # Блокировка и жалобы модераторам
│   │   └── routes_analytics.py     # Дашборд показателей сообщества
│   ├── database/
│   │   └── repository.py           # Асинхронный репозиторий SQLite (aiosqlite)
│   ├── engine/
│   │   └── matchmaking.py          # Алгоритмы расстояния и индекса сходства
│   ├── models/
│   │   ├── user.py                 # Схемы профилей и карточек кандидатов
│   │   ├── match.py                # Схемы свайпов и совпадений
│   │   ├── message.py              # Схемы сообщений
│   │   ├── story.py                # Схемы историй
│   │   ├── wallet.py               # Схемы кошелька и подарков
│   │   ├── safety.py               # Схемы блокировок и отчетов
│   │   └── analytics.py            # Схемы аналитики
│   ├── app.py                      # Фабрика приложения FastAPI
│   ├── config.py                   # Конфигурация Pydantic
│   └── main.py                     # Скрипт запуска Uvicorn
├── tests/
│   ├── conftest.py                 # Фикстуры pytest
│   ├── test_config.py              # Тесты конфигурации
│   ├── test_engine.py              # Тесты математики матчинга
│   ├── test_database.py            # Интеграционные тесты базы данных
│   ├── test_api_profiles.py        # Тесты профилей и валидации 18+
│   ├── test_api_discovery_and_swipes.py # Тесты ленты поиска и свайпов
│   ├── test_api_messages_and_stories.py # Тесты чата и историй
│   └── test_api_wallet_safety_and_analytics.py # Тесты кошелька и модерации
├── Dockerfile                      # Production Docker-образ
├── docker-compose.yml              # Манифест Docker Compose
├── pyproject.toml                  # Конфигурация пакета Python
├── requirements.txt                # Зависимости
└── .env.example                    # Пример переменных окружения
```

---

## 🚀 Установка и Запуск

### Требования
- Python 3.11+
- Git

### 1. Клонирование и настройка окружения
```bash
git clone https://github.com/afzalbek-dev/usevgi-platform.git
cd usevgi-platform

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Настройка переменных окружения
```bash
cp .env.example .env
```
Основные параметры:
```env
APP_ENV=production
HOST=0.0.0.0
PORT=8000
DATABASE_URL=sqlite:///./usevgi.db
LOG_LEVEL=INFO
```

### 3. Запуск сервера
```bash
python3 src/usevgi/main.py
```
Или напрямую через Uvicorn:
```bash
uvicorn usevgi.app:create_app --factory --host 0.0.0.0 --port 8000 --reload
```

- **OpenAPI Документация:** [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc Документация:** [http://localhost:8000/redoc](http://localhost:8000/redoc)
- **Проверка здоровья (Health Check):** [http://localhost:8000/health](http://localhost:8000/health)

---

## 🐳 Запуск через Docker

```bash
docker compose up -d --build
docker compose logs -f
```

---

## 🧪 Запуск Тестов

```bash
PYTHONPATH=src pytest -v tests/
```

Результаты тестов (24/24 passed — 100%):
```
tests/test_api_discovery_and_swipes.py::test_discovery_feed PASSED       [  4%]
tests/test_api_discovery_and_swipes.py::test_swipe_flow_and_matches PASSED [  8%]
tests/test_api_discovery_and_swipes.py::test_cannot_swipe_on_self PASSED [ 12%]
tests/test_api_messages_and_stories.py::test_messaging_api PASSED        [ 16%]
tests/test_api_messages_and_stories.py::test_stories_api PASSED          [ 20%]
tests/test_api_profiles.py::test_create_profile_success PASSED           [ 25%]
tests/test_api_profiles.py::test_create_profile_underage_rejection PASSED [ 29%]
tests/test_api_profiles.py::test_update_profile PASSED                   [ 33%]
tests/test_api_profiles.py::test_profile_not_found PASSED                [ 37%]
tests/test_api_wallet_safety_and_analytics.py::test_wallet_topup_and_gift PASSED [ 41%]
tests/test_api_wallet_safety_and_analytics.py::test_safety_block_and_report PASSED [ 45%]
tests/test_api_wallet_safety_and_analytics.py::test_analytics_and_health PASSED [ 50%]
tests/test_config.py::test_settings_defaults PASSED                      [ 54%]
tests/test_config.py::test_sqlite_path_resolution PASSED                 [ 58%]
tests/test_config.py::test_cached_settings PASSED                        [ 62%]
tests/test_database.py::test_initial_seeding PASSED                      [ 66%]
tests/test_database.py::test_user_profile_crud PASSED                    [ 70%]
tests/test_database.py::test_swipe_and_mutual_match PASSED               [ 75%]
tests/test_database.py::test_messages_flow PASSED                        [ 79%]
tests/test_database.py::test_gift_sending_and_coins_transfer PASSED      [ 83%]
tests/test_database.py::test_blocking_and_safety PASSED                  [ 87%]
tests/test_engine.py::test_haversine_distance PASSED                     [ 91%]
tests/test_engine.py::test_interest_similarity PASSED                    [ 95%]
tests/test_engine.py::test_candidate_evaluation PASSED                   [100%]

============================== 24 passed in 6.08s ==============================
```

---

## 📄 Лицензия

Распространяется под лицензией MIT.
Автор: [Afzalbek](https://github.com/afzalbek-dev).
