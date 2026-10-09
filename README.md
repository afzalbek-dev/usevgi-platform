# ❤️ USevgi Platform — Zamonaviy Ijtimoiy Tanishuv va Moslashtirish Ekotizimi

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688.svg?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Pydantic v2](https://img.shields.io/badge/Pydantic-v2.10+-e92063.svg)](https://docs.pydantic.dev/)
[![SQLite / aiosqlite](https://img.shields.io/badge/Database-aiosqlite-003B57.svg?logo=sqlite&logoColor=white)](https://sqlite.org)
[![Tests Passing](https://img.shields.io/badge/tests-24%2F24%20passed-brightgreen.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**USevgi Platform** — PHP/Laravel arxitekturasidan zamonaviy asinxron Python va FastAPI ekotizimiga to'liq modernizatsiya qilingan, aqlli moslashtirish (AI/Jaccard Matchmaking), geolokatsion masofa hisobi (Haversine Distance), surishlar (Swipes & Matches), real vaqtga tayyor chat, 24 soatlik Stories, virtual sovg'alar va xavfsizlik moderatsiyasiga ega to'laqonli ijtimoiy tanishuv platformasi.

> 🌐 Hujjatlar boshqa tillarda: [English (README.en.md)](README.en.md) | [Русский (README.ru.md)](README.ru.md)

---

## 🌟 Asosiy Imkoniyatlar

- **🎯 Aqlli Moslashtirish va Moslik Koeffitsiyenti (Matchmaking):**
  - Foydalanuvchilar qiziqishlari bo'yicha Jakkard (Jaccard Similarity) o'xshashlik indeksi.
  - Haversine formulasi asosida aniq geolokatsion masofani hisoblash (km).
  - Yosh va jinsiy afzalliklarni inobatga olgan holda shaxsiy moslik reytingi (15–99% ball).

- **💞 Surishlar va Avtomatik Juftlik (Swipes & Matches):**
  - Surish turlari: `like`, `pass`, `superlike`.
  - Ikkala tomon bir-biriga yoqqanida (`mutual like`) avtomatik juftlik (`Match`) yaratiladi.
  - Bloklangan yoki avval ko'rilgan foydalanuvchilar tasmadan avtomatik chetlatiladi.

- **💬 Xabarlar va Muloqot (Messaging):**
  - Juftlashgan foydalanuvchilar o'rtasida to'g'ridan-to'g'ri xabarlar almashinuvi (matn, rasm, ovozli xabar).
  - O'qilganlik holati (`is_read`) va suhbatlar tarixi.
  - Bloklangan foydalanuvchilarning xabar yuborishi cheklangan.

- **📸 24-Soatlik Tarixlar (Stories):**
  - Rasm va video formatdagi 24 soatdan so'ng avtomatik muddati tugaydigan Stories tizimi.
  - Ko'rishlar soni va tavsiflar (caption).

- **🎁 Virtual Hamyon va Sovg'alar (Wallet & Gifts):**
  - Virtual tangalar (Coins) hisobi.
  - Profilga virtual sovg'alar yuborish (Atirgul, Yurak, Shokolad, Olmos) va balans o'tkazmalari.
  - VIP / Premium obuna maqomi.

- **🛡️ Xavfsizlik va Moderatsiya (Safety & Moderation):**
  - 18 yoshdan kichik foydalanuvchilar ro'yxatdan o'tishini qat'iy bloklash.
  - Foydalanuvchini 1-klikda bloklash (aloqani uzish va juftlikni bekor qilish).
  - Admin moderatsiyasi uchun shikoyatlar (Spam, behayo kontent, soxta profil).

- **📈 Jamiyat Statistikasi (Community Analytics):**
  - Faol foydalanuvchilar, juftliklar soni, surishlar hajmi, yuborilgan sovg'alar va verifikatsiyalangan profillar tahlili.

---

## 🏗 Arxitektura va Kataloglar Tuzilishi

```
usevgi-platform/
├── src/usevgi/
│   ├── api/
│   │   ├── dependencies.py         # FastAPI dependency injection
│   │   ├── routes_profiles.py      # Profil yaratish, ko'rish va tahrirlash
│   │   ├── routes_discovery.py     # Moslashtirilgan tasma va surishlar (Swipes)
│   │   ├── routes_matches.py       # O'zaro juftliklar (Matches) ro'yxati
│   │   ├── routes_messages.py      # Xabarlar va suhbatlar
│   │   ├── routes_stories.py       # 24-soatlik hikoyalar (Stories)
│   │   ├── routes_wallet.py        # Hamyon, tangalar va sovg'alar (Gifts)
│   │   ├── routes_safety.py        # Bloklash va shikoyatlar (Moderation)
│   │   └── routes_analytics.py     # Jamiyat statistikasi paneli
│   ├── database/
│   │   └── repository.py           # Asinxron SQLite repository qatlami
│   ├── engine/
│   │   └── matchmaking.py          # Geodistance va qiziqishlar o'xshashligi mexanizmi
│   ├── models/
│   │   ├── user.py                 # Profil va nomzod modellari
│   │   ├── match.py                # Surishlar va juftliklar modellari
│   │   ├── message.py              # Xabarlar modellari
│   │   ├── story.py                # Tarixlar (Stories) modellari
│   │   ├── wallet.py               # Tangalar va sovg'alar modellari
│   │   ├── safety.py               # Blok va shikoyat modellari
│   │   └── analytics.py            # Analitika modellari
│   ├── app.py                      # FastAPI factory va CORS
│   ├── config.py                   # Pydantic konfiguratsiyasi
│   └── main.py                     # Uvicorn launcher
├── tests/
│   ├── conftest.py                 # Pytest fixturalari va xotiradagi test bazasi
│   ├── test_config.py              # Konfiguratsiya testlari
│   ├── test_engine.py              # Geodistance va moslashtirish testlari
│   ├── test_database.py            # Baza operatsiyalari va sovg'alar testlari
│   ├── test_api_profiles.py        # Profil va yosh validatsiyasi testlari
│   ├── test_api_discovery_and_swipes.py # Surish va juftlik API testlari
│   ├── test_api_messages_and_stories.py # Xabarlar va Stories API testlari
│   └── test_api_wallet_safety_and_analytics.py # Hamyon va moderatsiya testlari
├── Dockerfile                      # Production Docker container
├── docker-compose.yml              # Konteyner manifesti
├── pyproject.toml                  # Python metama'lumotlari
├── requirements.txt                # Kutubxonalar ro'yxati
└── .env.example                    # Muhit o'zgaruvchilari namunasi
```

---

## 🚀 O'rnatish va Ishga Tushirish

### 1. Talablar
- Python 3.11+
- Git

### 2. Virtual muhit va o'rnatish
```bash
git clone https://github.com/afzalbek-dev/usevgi-platform.git
cd usevgi-platform

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Konfiguratsiyani sozlash
```bash
cp .env.example .env
```
`.env` faylidagi sozlamalar:
```env
APP_ENV=production
HOST=0.0.0.0
PORT=8000
DATABASE_URL=sqlite:///./usevgi.db
LOG_LEVEL=INFO
```

### 4. Serverni ishga tushirish
```bash
python3 src/usevgi/main.py
```
Yoki to'g'ridan-to'g'ri Uvicorn orqali:
```bash
uvicorn usevgi.app:create_app --factory --host 0.0.0.0 --port 8000 --reload
```

- **Swagger Hujjatlari:** [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc Hujjatlari:** [http://localhost:8000/redoc](http://localhost:8000/redoc)
- **Salomatlik tekshiruvi:** [http://localhost:8000/health](http://localhost:8000/health)

---

## 🐳 Docker orqali ishga tushirish

```bash
docker compose up -d --build
docker compose logs -f
```

---

## 🧪 Avtomatlashtirilgan Testlar

```bash
PYTHONPATH=src pytest -v tests/
```

Natijalar (24/24 passed — 100% muvaffaqiyatli):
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

## 📡 API Manzillari Xulosasi

| Metod | Yo'l | Tavsif |
|---|---|---|
| `GET` | `/health` | Xizmat va DB holati tekshiruvi |
| `POST` | `/api/profiles` | Yangi profil ro'yxatdan o'tkazish (18+ tekshiruv) |
| `GET` | `/api/profiles/{id}` | Profil ma'lumotlarini olish |
| `PATCH` | `/api/profiles/{id}` | Profilni tahrirlash (bio, qiziqishlar, premium) |
| `GET` | `/api/discovery/feed` | Masofa va qiziqishlarga ko'ra saralangan tasma |
| `POST` | `/api/discovery/swipe` | Surish (`like`, `pass`, `superlike`) va juftlik aniqlash |
| `GET` | `/api/matches` | O'zaro mos kelgan juftliklar ro'yxati |
| `POST` | `/api/messages` | Xabar yuborish (matn, rasm, ovoz) |
| `GET` | `/api/messages/conversation` | Suhbat tarixi |
| `POST` | `/api/stories` | 24 soatlik hikoya joylash |
| `GET` | `/api/stories` | Faol hikoyalar ro'yxati |
| `POST` | `/api/wallet/topup` | Tangalar hisobini to'ldirish |
| `POST` | `/api/wallet/send-gift` | Virtual sovg'a jo'natish |
| `POST` | `/api/safety/block` | Foydalanuvchini bloklash |
| `POST` | `/api/safety/report` | Moderatsiyaga shikoyat yuborish |
| `GET` | `/api/analytics/overview` | Jamiyat statistikasi ko'rsatkichlari |

---

## 📄 Litsenziya

MIT Litsenziyasi ostida taqdim etilgan.
Muallif: [Afzalbek](https://github.com/afzalbek-dev).
