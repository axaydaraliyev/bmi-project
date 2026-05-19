# M-39 Mobile Network Coverage Monitoring System

Full-stack telecom monitoring platform for BTS coverage visualization, vehicle movement simulation, signal strength calculation and handover analysis on the M-39 route.

## Stack

- Frontend: React, Tailwind CSS, Leaflet.js, Axios, Chart.js
- Backend: Python Flask, Flask REST API, SQLAlchemy, JWT
- Database: PostgreSQL
- Search: M-39 magistrali, yo'nalishdagi hududlar, BTS nomlari va OpenStreetMap orqali real yo'l/joylar bo'yicha xaritada qidiruv

## Local Run

Backend:

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
flask --app app init-db
flask --app app seed-demo
flask --app app run --port 5001
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

`frontend` papkasida `npm run dev` backend (`http://localhost:5001`) va frontend (`http://localhost:5173`) serverlarini birga ishga tushiradi. Faqat frontendni alohida ishga tushirish kerak bo'lsa:

```bash
npm run dev:frontend
```

Default demo user after `seed-demo`:

- username: `admin`
- password: `admin123`

The included `backend/.env.example` is configured for PostgreSQL. This workspace also has a local `backend/.env` using SQLite so the demo can run on a machine without PostgreSQL installed. The local frontend `.env` points to `http://localhost:5001/api`.

Docker:

```bash
cd docker
docker compose up --build
```
