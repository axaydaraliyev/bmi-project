# M-39 Monitoring API

Base URL: `http://localhost:5000/api`

All endpoints except auth require `Authorization: Bearer <token>`.

## Auth

- `POST /auth/register`
- `POST /auth/login`

## BTS

- `GET /bts`
- `POST /bts`
- `PUT /bts/:id`
- `DELETE /bts/:id`

## Vehicles

- `GET /vehicles`
- `POST /vehicles/location`

## Signal

- `POST /signal/calculate`

## Handover

- `POST /handover/check`

## Search

- `GET /search?q=m39`

## Analytics

- `GET /analytics/summary`
- `GET /analytics/coverage`
- `GET /analytics/handover`
- `GET /analytics/bts-load`
