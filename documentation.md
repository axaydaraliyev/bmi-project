# Documentation: M-39 Mobile Network Coverage Monitoring System

## Qilingan ishlar

Ushbu papka ichida M-39 magistrali uchun mobil aloqa qamrovini monitoring qilishga mo'ljallangan full-stack loyiha yaratildi. Loyiha backend, frontend, database, docker va docs qismlariga ajratildi.

Loyiha uchun alohida foydalanuvchi va texnik qo'llanma `qollanma.md` fayliga yozildi.

## Yaratilgan tuzilma

- `backend/` - Flask REST API, JWT authentication, SQLAlchemy models, signal va handover servislar.
- `frontend/` - React dashboard, Tailwind CSS dizayn, Leaflet map, Chart.js grafiklar.
- `database/` - PostgreSQL schema va boshlang'ich seed SQL fayllari.
- `docker/` - PostgreSQL, backend va frontend uchun Docker Compose konfiguratsiyasi.
- `docs/` - API endpointlari bo'yicha qisqa hujjat.

## Backend ishlari

- Flask app factory yaratildi.
- JWT asosidagi login/register tizimi qo'shildi.
- `users`, `bts`, `vehicles`, `signal_logs`, `handover_logs` modellari yozildi.
- BTS CRUD endpointlari qo'shildi.
- Vehicle location update endpointi qo'shildi.
- Signal hisoblash engine yozildi:
  - Haversine formula orqali masofa hisoblanadi.
  - `Pr = Pt - 10n log10(d)` modeli orqali RSSI aniqlanadi.
  - Signal `good`, `weak`, `dead_zone` holatlariga ajratiladi.
- Handover engine yozildi:
  - `RSSI_new > RSSI_old + hysteresis` sharti tekshiriladi.
  - Ping-pong effektini kamaytirish uchun minimal interval guard qo'shildi.
  - Handover loglari bazaga saqlanadi.
- Analytics endpointlari qo'shildi:
  - Coverage report
  - Handover report
  - BTS load report
  - Dashboard summary
- Demo ma'lumot kiritish uchun `flask --app app seed-demo` komandasi qo'shildi.
- PostgreSQL ulanishi uchun `psycopg[binary]` driveri tanlandi va `postgresql+psycopg://...` URL formati ishlatildi.

## Frontend ishlari

- React + Vite loyihasi yaratildi.
- Tailwind CSS bilan dark mode telecom dashboard dizayni yozildi.
- Foydalanuvchi interfeysidagi asosiy matnlar o'zbek tiliga o'tkazildi.
- Login/register sahifasi yaratildi.
- Dashboard sahifasi yaratildi:
  - Active BTS
  - Vehicle count
  - Coverage percentage
  - Handover count
  - Average signal
- BTS Management sahifasi yaratildi:
  - Create BTS
  - Update BTS
  - Delete BTS
  - Mapda BTS marker va coverage circle ko'rsatish
- Live Monitoring sahifasi yaratildi:
  - M-39 route bo'yicha test vehicle harakati
  - Backendga koordinata yuborish
  - Active BTS va signal natijasini ko'rsatish
  - Handover holatini ko'rsatish
- Analytics sahifasi yaratildi:
  - Signal over time/route chart
  - BTS usage chart
  - Recent handover logs
- Settings sahifasi yaratildi.
- Backenddan keladigan `status`, `quality` va handover sabab qiymatlari frontendda o'zbekcha ko'rinishda chiqariladigan qilindi.
- Xarita uchun qidiruv funksiyasi qo'shildi: `m39`, `m-39`, `magistral`, shahar nomlari yoki BTS nomi yozilganda tegishli obyekt topiladi va xarita o'sha joyga fokuslanadi.
- Qidiruv OpenStreetMap Nominatim servisi bilan kengaytirildi: `m37` yoki boshqa real yo'l/joy nomlari ham qidiriladi. Internet bo'lmasa local M-39/BTS qidiruvi ishlashda davom etadi.

## API endpointlari

- `POST /api/auth/login`
- `POST /api/auth/register`
- `GET /api/bts`
- `POST /api/bts`
- `PUT /api/bts/:id`
- `DELETE /api/bts/:id`
- `GET /api/vehicles`
- `POST /api/vehicles/location`
- `POST /api/signal/calculate`
- `POST /api/handover/check`
- `GET /api/search?q=m39`
- `GET /api/analytics/summary`
- `GET /api/analytics/coverage`
- `GET /api/analytics/handover`
- `GET /api/analytics/bts-load`

## Ishga tushirish

Backend:

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
flask --app app init-db
flask --app app seed-demo
flask --app app run
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

`frontend` papkasidagi `npm run dev` komandasi `concurrently` orqali ikkita servisni birga ishga tushiradi:

- Backend: `http://localhost:5001`
- Frontend: `http://localhost:5173`

Faqat frontendni alohida ishga tushirish uchun `npm run dev:frontend` ishlatiladi.

Brauzerda asosiy dastur `http://localhost:5173` orqali ochiladi. Backend `http://localhost:5001` portda ishlaydi; bu API server bo'lgani uchun frontend o'rniga API ma'lumotlarini qaytaradi. 404 chalkashligini oldini olish uchun backend root route ham qo'shildi.

Docker:

```bash
cd docker
docker compose up --build
```

## Demo login

- Username: `admin`
- Password: `admin123`

## Muhim eslatma

`database/seed.sql` ichida password hash qo'lda berilmagan. Demo admin foydalanuvchini to'g'ri parol hash bilan yaratish uchun backenddagi `flask --app app seed-demo` komandasi ishlatiladi.

Bu kompyuterda Docker va PostgreSQL topilmadi, shuning uchun mahalliy demo uchun `backend/.env` faylida `sqlite:///m39_dev.db` ishlatildi. Production/PostgreSQL sozlamasi `backend/.env.example`, `database/schema.sql` va `docker/docker-compose.yml` ichida tayyor turibdi. Windowsda `5000` port eski process bilan band ko'ringani uchun mahalliy backend `5001` portda ishga tushirildi va `frontend/.env` shu portga sozlandi.
