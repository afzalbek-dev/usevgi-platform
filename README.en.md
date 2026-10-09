# ❤️ USevgi Platform — Scalable Social & Dating Backend Ecosystem

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688.svg?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Pydantic v2](https://img.shields.io/badge/Pydantic-v2.10+-e92063.svg)](https://docs.pydantic.dev/)
[![SQLite / aiosqlite](https://img.shields.io/badge/Database-aiosqlite-003B57.svg?logo=sqlite&logoColor=white)](https://sqlite.org)
[![Tests Passing](https://img.shields.io/badge/tests-24%2F24%20passed-brightgreen.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**USevgi Platform** is a modernized, asynchronous Python and FastAPI backend ecosystem migrated from legacy Laravel/PHP architecture. It delivers algorithmic compatibility matchmaking (Jaccard similarity + Haversine geolocation distance), discovery swipes, mutual match detection, messaging, 24-hour disappearing Stories, virtual gifts, and safety moderation workflows.

> 🌐 Documentation in other languages: [O'zbekcha (README.md)](README.md) | [Русский (README.ru.md)](README.ru.md)

---

## 🌟 Key Features

- **🎯 Algorithmic Matchmaking & Compatibility Scoring:**
  - Jaccard similarity index computed across user interest tags.
  - Spherical surface distance calculation via the Haversine formula (km).
  - Age closeness and gender preference filtration yielding a normalized 15–99% compatibility score.

- **💞 Discovery Swipes & Mutual Match Creation:**
  - Swipes: `like`, `pass`, `superlike`.
  - Automatic `Match` generation whenever a mutual like occurs.
  - Automatic exclusion of swiped candidates, blocked profiles, or deactivated accounts.

- **💬 Real-Time Ready Messaging Engine:**
  - Direct 1-on-1 conversations between matched users (text, images, voice notes).
  - Delivery and read receipts tracking (`is_read`).
  - Strict block enforcement preventing messages from restricted parties.

- **📸 24-Hour Disappearing Stories:**
  - Ephemeral media stories with automatic 24-hour expiration.
  - Impression tracking and captions.

- **🎁 Virtual Wallet, Coins & Gifts:**
  - In-app credits and coins wallet.
  - Interactive virtual gifts (Roses, Hearts, Chocolates, Diamonds) with atomic coin transfer.
  - VIP / Premium subscription flags.

- **🛡️ Safety & Community Moderation:**
  - Mandatory age validation (age >= 18 strictly enforced).
  - 1-click blocking with automatic match deactivation.
  - User reporting pipeline (spam, harassment, inappropriate content).

- **📈 Community Analytics:**
  - Real-time counters for active members, verified users, mutual matches, total swipes, and gifts exchanged.

---

## 🏗 Architecture & Codebase Layout

```
usevgi-platform/
├── src/usevgi/
│   ├── api/
│   │   ├── dependencies.py         # FastAPI dependency injection
│   │   ├── routes_profiles.py      # Profile registration and update
│   │   ├── routes_discovery.py     # Discovery feed and swipe endpoints
│   │   ├── routes_matches.py       # Active mutual matches list
│   │   ├── routes_messages.py      # Direct messaging and conversation history
│   │   ├── routes_stories.py       # 24-hour ephemeral stories
│   │   ├── routes_wallet.py        # Coins top-up and virtual gifts
│   │   ├── routes_safety.py        # Blocking and abuse reporting
│   │   └── routes_analytics.py     # Platform analytics dashboard
│   ├── database/
│   │   └── repository.py           # Async SQLite repository layer
│   ├── engine/
│   │   └── matchmaking.py          # Geodistance & Jaccard compatibility engine
│   ├── models/
│   │   ├── user.py                 # Profile and candidate schemas
│   │   ├── match.py                # Swipes and match schemas
│   │   ├── message.py              # Messaging schemas
│   │   ├── story.py                # Ephemeral story schemas
│   │   ├── wallet.py               # Coins and gift transaction schemas
│   │   ├── safety.py               # Blocking and report schemas
│   │   └── analytics.py            # Analytics schemas
│   ├── app.py                      # FastAPI application factory
│   ├── config.py                   # Pydantic configuration settings
│   └── main.py                     # Server launch script
├── tests/
│   ├── conftest.py                 # Pytest fixtures and mock DB
│   ├── test_config.py              # Configuration tests
│   ├── test_engine.py              # Matchmaking math tests
│   ├── test_database.py            # Repository integration tests
│   ├── test_api_profiles.py        # Profile and age validation tests
│   ├── test_api_discovery_and_swipes.py # Swipes and matching tests
│   ├── test_api_messages_and_stories.py # Messaging and stories tests
│   └── test_api_wallet_safety_and_analytics.py # Wallet, safety and health tests
├── Dockerfile                      # Production container image
├── docker-compose.yml              # Container compose orchestration
├── pyproject.toml                  # Python package metadata
├── requirements.txt                # Dependencies list
└── .env.example                    # Sample environment variables
```

---

## 🚀 Installation & Quick Start

### Prerequisites
- Python 3.11+
- Git

### 1. Clone & Set Up Environment
```bash
git clone https://github.com/afzalbek-dev/usevgi-platform.git
cd usevgi-platform

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure Environment
```bash
cp .env.example .env
```
Key configuration settings:
```env
APP_ENV=production
HOST=0.0.0.0
PORT=8000
DATABASE_URL=sqlite:///./usevgi.db
LOG_LEVEL=INFO
```

### 3. Run Application
```bash
python3 src/usevgi/main.py
```
Or via Uvicorn:
```bash
uvicorn usevgi.app:create_app --factory --host 0.0.0.0 --port 8000 --reload
```

- **OpenAPI Documentation:** [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc Documentation:** [http://localhost:8000/redoc](http://localhost:8000/redoc)
- **Health Check:** [http://localhost:8000/health](http://localhost:8000/health)

---

## 🐳 Docker Deployment

```bash
docker compose up -d --build
docker compose logs -f
```

---

## 🧪 Automated Testing

```bash
PYTHONPATH=src pytest -v tests/
```

Test Results (24/24 passed — 100% pass rate):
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

## 📡 API Endpoints Summary

| Method | Path | Description |
|---|---|---|
| `GET` | `/health` | Service and database health check |
| `POST` | `/api/profiles` | Register profile with age verification |
| `GET` | `/api/profiles/{id}` | Retrieve individual profile details |
| `PATCH` | `/api/profiles/{id}` | Update profile bio, city, interests, or premium |
| `GET` | `/api/discovery/feed` | Algorithmic discovery candidates feed |
| `POST` | `/api/discovery/swipe` | Submit swipe action and detect mutual matches |
| `GET` | `/api/matches` | Retrieve user active mutual matches |
| `POST` | `/api/messages` | Send direct message (text, media, voice) |
| `GET` | `/api/messages/conversation` | Query chat history |
| `POST` | `/api/stories` | Publish 24-hour ephemeral story |
| `GET` | `/api/stories` | Retrieve active community stories |
| `POST` | `/api/wallet/topup` | Credit virtual coins balance |
| `POST` | `/api/wallet/send-gift` | Send virtual gift with coin transfer |
| `POST` | `/api/safety/block` | Block user profile |
| `POST` | `/api/safety/report` | Submit abuse moderation report |
| `GET` | `/api/analytics/overview` | Community and engagement metrics |

---

## 📄 License

MIT License.
Author: [Afzalbek](https://github.com/afzalbek-dev).
