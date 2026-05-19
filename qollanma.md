# M-39 mobil aloqa qamrovi monitoring tizimi bo'yicha qo'llanma

## 1. Loyiha haqida

Ushbu loyiha M-39 avtomobil yo'li bo'ylab mobil aloqa qamrovini nazorat qilish, BTS stansiyalarni xaritada ko'rsatish, harakatlanayotgan transport vositasini simulyatsiya qilish, signal kuchini hisoblash va BTSlar orasida handover jarayonini tahlil qilish uchun ishlab chiqildi.

Tizim full-stack ko'rinishda yaratilgan:

- Frontend: React, Tailwind CSS, Leaflet.js, Axios, Chart.js
- Backend: Python Flask, Flask REST API, SQLAlchemy, JWT authentication
- Ma'lumotlar bazasi: PostgreSQL uchun schema tayyorlangan, local demo uchun SQLite ishlatilgan

Asosiy dastur brauzerda ochiladi:

```text
http://localhost:5173
```

Backend API server:

```text
http://localhost:5001
```

## 2. Loyihaning asosiy vazifasi

Loyihaning asosiy vazifasi M-39 yo'nalishida mobil tarmoq ishlashini model qilishdan iborat. Tizim quyidagi ishlarni bajaradi:

- BTS minoralarini xaritada ko'rsatadi.
- BTS qamrov radiusini aylana ko'rinishida chizadi.
- Transport vositasining M-39 yo'nalishi bo'yicha harakatini simulyatsiya qiladi.
- Har bir koordinatada eng yaqin va eng yaxshi signal beruvchi BTSni aniqlaydi.
- Signal kuchini matematik model asosida hisoblaydi.
- Signal zaif yoki yo'q zonalarni aniqlaydi.
- Transport bir BTSdan boshqasiga o'tishi kerak bo'lsa, handover hodisasini qayd etadi.
- Qidiruv orqali M-39 magistrali, yo'nalishdagi shaharlar yoki BTS stansiyalarni topadi.
- Dashboard va grafiklar orqali umumiy tahlil beradi.

## 3. Loyiha papkalari

Loyiha quyidagi asosiy papkalardan tashkil topgan:

```text
backend/
frontend/
database/
docker/
docs/
documentation.md
qollanma.md
README.md
```

### backend

`backend/` papkasida Flask API joylashgan. Bu qism login, register, BTS CRUD, vehicle tracking, signal calculation, handover va analytics vazifalarini bajaradi.

Muhim fayllar:

- `app.py` - Flask ilovasining asosiy kirish nuqtasi.
- `models.py` - database jadvallari modellari.
- `config.py` - konfiguratsiya va environment sozlamalari.
- `routes/` - API endpointlar.
- `services/` - signal, handover va analytics biznes-logikasi.
- `.env` - local demo sozlamalari.
- `.env.example` - PostgreSQL production sozlamasi namunasi.

### frontend

`frontend/` papkasida React ilovasi joylashgan. Bu qism foydalanuvchi interfeysi, xarita, dashboard, grafiklar va boshqaruv sahifalarini ko'rsatadi.

Muhim fayllar:

- `src/App.jsx` - sahifalar navigatsiyasi.
- `src/pages/` - asosiy sahifalar.
- `src/components/` - qayta ishlatiladigan komponentlar.
- `src/api/client.js` - backend API bilan aloqa.
- `.env` - frontend API manzili.

### database

`database/` papkasida PostgreSQL uchun schema va seed fayllari bor.

- `schema.sql` - jadvallar yaratish SQL kodi.
- `seed.sql` - boshlang'ich BTS ma'lumotlari.

### docker

`docker/` papkasida Docker Compose konfiguratsiyasi bor. U PostgreSQL, backend va frontendni container orqali ishga tushirish uchun tayyorlangan.

## 4. Ishga tushirish tartibi

VS Code terminalida quyidagi buyruqlarni bajaring:

```powershell
cd "D:\Desktop\BMI uchun maxsus\frontend"
npm run dev
```

Bu buyruq ikkita serverni birga ishga tushiradi:

- Backend: `http://localhost:5001`
- Frontend: `http://localhost:5173`

Brauzerda quyidagi manzilni oching:

```text
http://localhost:5173
```

## 5. Demo login

Tizimga kirish uchun demo foydalanuvchi:

```text
Foydalanuvchi nomi: admin
Parol: admin123
```

## 6. Frontend sahifalari va vazifalari

### 6.1 Login sahifasi

Login sahifasida foydalanuvchi tizimga kiradi yoki yangi hisob yaratadi.

Vazifalari:

- foydalanuvchi nomi va parol orqali kirish;
- yangi foydalanuvchi ro'yxatdan o'tkazish;
- backenddan JWT token olish;
- tokenni browser localStorage qismida saqlash;
- token orqali himoyalangan sahifalarga ruxsat berish.

### 6.2 Bosh panel

Bosh panel tizimning umumiy holatini ko'rsatadi.

Ko'rsatiladigan ma'lumotlar:

- faol BTS soni;
- transportlar soni;
- qamrov foizi;
- handoverlar soni;
- o'rtacha signal qiymati;
- M-39 yo'nalishi xaritasi;
- signal grafiklari.

Bu sahifa operatorga tarmoq holatini tez baholash imkonini beradi.

### 6.3 BTS boshqaruvi

BTS boshqaruvi sahifasida baza stansiyalar bilan ishlanadi.

Vazifalari:

- yangi BTS qo'shish;
- mavjud BTSni tahrirlash;
- BTSni o'chirish;
- BTS koordinatalarini xaritada ko'rish;
- BTS qamrov radiusini xaritada aylana ko'rinishida ko'rish;
- BTS holatini belgilash.
- qidiruv orqali M-39 magistralini yoki BTS nomini xaritada tez topish.

BTS obyektida quyidagi ma'lumotlar saqlanadi:

- id;
- nomi;
- latitude;
- longitude;
- radius;
- frequency;
- transmission_power;
- status.

### 6.4 Jonli monitoring

Jonli monitoring sahifasi transport harakatini simulyatsiya qiladi.

Vazifalari:

- M-39 yo'nalishi bo'yicha transport koordinatasini o'zgartirish;
- har bir nuqtada backendga transport koordinatasini yuborish;
- joriy signal kuchini ko'rsatish;
- eng yaxshi BTSni aniqlash;
- qo'shni BTS signallarini taqqoslash;
- handover ishga tushgan yoki tushmaganini ko'rsatish.
- xaritadagi qidiruv oynasi orqali `m39`, `m-39`, `magistral`, `Toshkent`, `Sirdaryo`, `Jizzax`, `Samarqand` yoki BTS nomlarini topish.

`Simulyatsiyani boshlash` tugmasi bosilganda transport harakati boshlanadi.

### 6.7 Xaritadagi qidiruv

Xaritaning yuqori chap qismida qidiruv oynasi mavjud. Qidiruv local M-39 ma'lumotlari va OpenStreetMap real xaritasi bo'yicha ishlaydi.

- `m39`
- `m-39`
- `m 39`
- `magistral`
- `Toshkent`
- `Sirdaryo`
- `Jizzax`
- `Samarqand`
- mavjud BTS nomlari
- real xaritadagi yo'l yoki joy nomlari, masalan `m37`, `a373`, `Farg'ona`, `Buxoro`

Masalan, foydalanuvchi `m39` deb yozib `Qidirish` tugmasini bossa, tizim M-39 magistralini topadi va xaritani shu yo'nalishga yaqinlashtiradi. Agar BTS nomi yozilsa, xarita shu BTS stansiya joylashuviga fokuslanadi.

Real xarita qidiruvi OpenStreetMap Nominatim servisi orqali bajariladi. Bu qism ishlashi uchun internet aloqasi kerak. Internet bo'lmasa ham tizim local M-39 va BTS qidiruv natijalarini ko'rsatishda davom etadi.

### 6.5 Tahlillar

Tahlillar sahifasi tarmoq sifati bo'yicha hisobotlarni ko'rsatadi.

Ko'rsatiladigan ma'lumotlar:

- qamrov foizi;
- zaif signal zonalari;
- signal yo'q zonalar;
- M-39 yo'nalishidagi signal grafigi;
- BTSdan foydalanish grafigi;
- so'nggi handover jurnallari.

Bu sahifa tarmoqni optimallashtirish uchun kerakli ma'lumotlarni beradi.

### 6.6 Sozlamalar

Sozlamalar sahifasida tizimda ishlatiladigan asosiy parametrlar ko'rsatiladi:

- muhit koeffitsiyenti;
- handover sezgirlik chegarasi;
- ping-pong himoyasi;
- API yangilanish oralig'i.

## 7. Backend modullari va vazifalari

### 7.1 Authentication moduli

Authentication moduli foydalanuvchi xavfsizligini ta'minlaydi.

Endpointlar:

```text
POST /api/auth/login
POST /api/auth/register
```

Vazifalari:

- foydalanuvchini ro'yxatdan o'tkazish;
- parolni hash ko'rinishida saqlash;
- login paytida parolni tekshirish;
- JWT token yaratish;
- himoyalangan endpointlarga token orqali kirish.

### 7.2 BTS moduli

BTS moduli baza stansiyalarni boshqaradi.

Endpointlar:

```text
GET /api/bts
POST /api/bts
PUT /api/bts/:id
DELETE /api/bts/:id
```

Vazifalari:

- barcha BTSlarni olish;
- yangi BTS yaratish;
- BTS ma'lumotlarini yangilash;
- BTSni o'chirish;
- xaritada ko'rsatish uchun frontendga koordinatalarni qaytarish.

### 7.3 Vehicle moduli

Vehicle moduli transportlar bilan ishlaydi.

Endpointlar:

```text
GET /api/vehicles
POST /api/vehicles/location
```

Vazifalari:

- transportlar ro'yxatini olish;
- transport koordinatasini yangilash;
- harakat paytida signalni hisoblash;
- transportning joriy BTS ulanishini yangilash.

### 7.4 Signal hisoblash moduli

Signal moduli BTS va transport orasidagi signal kuchini hisoblaydi.

Endpoint:

```text
POST /api/signal/calculate
```

Ishlatilgan model:

```text
Pr = Pt - 10n log10(d)
```

Bu yerda:

- `Pr` - qabul qilingan signal kuchi;
- `Pt` - BTS uzatuvchi quvvati;
- `n` - muhit koeffitsiyenti;
- `d` - BTS va transport orasidagi masofa.

Masofa Haversine formulasi orqali hisoblanadi. Signal sifati uch turga ajratiladi:

- yaxshi signal;
- zaif signal;
- signal yo'q zona.

### 7.5 Handover moduli

Handover moduli transport bir BTSdan boshqasiga o'tishi kerakligini aniqlaydi.

Endpoint:

```text
POST /api/handover/check
```

Handover sharti:

```text
RSSI_new > RSSI_old + hysteresis
```

Vazifalari:

- joriy BTS signalini aniqlash;
- qo'shni BTS signalini hisoblash;
- signal kuchliroq BTSni tanlash;
- handover sharti bajarilsa, transportni yangi BTSga ulash;
- handover hodisasini bazaga yozish;
- ping-pong effektini kamaytirish.

### 7.6 Analytics moduli

Analytics moduli monitoring natijalarini hisobotga aylantiradi.

Endpointlar:

```text
GET /api/analytics/summary
GET /api/analytics/coverage
GET /api/analytics/handover
GET /api/analytics/bts-load
```

Vazifalari:

- umumiy dashboard statistikasi;
- M-39 qamrov foizi;
- zaif signal zonalari;
- signal yo'q zonalar;
- BTS yuklamasi;
- handover statistikasi.

### 7.7 Search moduli

Search moduli xaritada kerakli obyektni topish uchun ishlatiladi.

Endpoint:

```text
GET /api/search?q=m39
```

Vazifalari:

- M-39 magistralini topish;
- M-39 yo'nalishidagi asosiy hududlarni topish;
- BTS nomi bo'yicha qidirish;
- OpenStreetMap orqali real yo'l va joy nomlarini qidirish;
- topilgan obyekt koordinatasi yoki route bounds qiymatini frontendga qaytarish;
- frontend xaritasini topilgan joyga fokuslash.

## 8. Ma'lumotlar bazasi jadvallari

### users

Foydalanuvchilar ma'lumotlari saqlanadi.

Maydonlar:

- id;
- username;
- email;
- password_hash.

### bts

BTS stansiyalar ma'lumotlari saqlanadi.

Maydonlar:

- id;
- name;
- latitude;
- longitude;
- radius;
- frequency;
- transmission_power;
- status.

### vehicles

Transport vositalari ma'lumotlari saqlanadi.

Maydonlar:

- id;
- name;
- latitude;
- longitude;
- speed;
- current_bts.

### signal_logs

Signal hisoblash natijalari saqlanadi.

Maydonlar:

- id;
- vehicle_id;
- bts_id;
- signal_strength;
- timestamp.

### handover_logs

Handover hodisalari saqlanadi.

Maydonlar:

- id;
- vehicle_id;
- old_bts;
- new_bts;
- timestamp.

## 9. Foydalanuvchi qanday ishlaydi

Tizimdan foydalanish tartibi:

1. VS Code terminalida `frontend` papkasiga kiriladi.
2. `npm run dev` buyrug'i bajariladi.
3. Brauzerda `http://localhost:5173` ochiladi.
4. `admin / admin123` orqali tizimga kiriladi.
5. `BTS boshqaruvi` sahifasida BTSlar ko'riladi yoki yangi BTS qo'shiladi.
6. `Jonli monitoring` sahifasida simulyatsiya boshlanadi.
7. Xaritadagi qidiruv oynasiga `m39` yozib magistral topiladi.
8. Transport harakati xaritada kuzatiladi.
9. Signal kuchi va handover holati tekshiriladi.
10. `Tahlillar` sahifasida qamrov va handover statistikasi ko'riladi.

## 10. BMI himoyasida tushuntirish uchun qisqa izoh

Ushbu tizim M-39 yo'nalishida mobil aloqa qamrovini monitoring qilishga mo'ljallangan. Tizimda BTS stansiyalar xaritada joylashtiriladi, ularning qamrov radiusi ko'rsatiladi va transport harakati simulyatsiya qilinadi. Transport har bir nuqtaga yetganda backendga koordinata yuboradi. Backend BTSlar orasidagi masofani hisoblab, signal kuchini aniqlaydi. Agar boshqa BTS signali joriy BTS signalidan hysteresis qiymatidan yuqori bo'lsa, handover bajariladi. Barcha signal va handover natijalari tahlil sahifasida ko'rsatiladi.

Xaritada qidiruv funksiyasi ham mavjud. Masalan, `m39` deb yozilganda tizim M-39 magistralini topadi va xaritani shu yo'nalishga yaqinlashtiradi.

## 11. Texnik tekshiruv

Loyihada quyidagi tekshiruvlar bajarildi:

- frontend build tekshirildi;
- backend endpointlari tekshirildi;
- login endpointi token qaytarishi tekshirildi;
- BTS va analytics endpointlari ishlashi tekshirildi;
- frontend o'zbekcha interfeysga o'tkazildi;
- backend root route 404 bermaydigan qilindi.
- `GET /api/search?q=m39` endpointi tekshirildi va `M-39 magistrali` natijasi qaytishi tasdiqlandi.

Frontend build tekshirish buyrug'i:

```powershell
cd "D:\Desktop\BMI uchun maxsus\frontend"
npm run build
```

## 12. Muhim eslatmalar

Local demo hozir SQLite bilan ishlaydi:

```text
backend/.env
DATABASE_URL=sqlite:///m39_dev.db
```

PostgreSQL uchun production sozlama quyidagi fayllarda tayyor:

- `backend/.env.example`
- `database/schema.sql`
- `docker/docker-compose.yml`

Asosiy frontend manzili:

```text
http://localhost:5173
```

Backend API manzili:

```text
http://localhost:5001/api
```
