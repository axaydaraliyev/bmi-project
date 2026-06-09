@echo off
SETLOCAL EnableDelayedExpansion

echo =======================================================
echo    M-39 Monitoring Loyihasini Ishga Tushirish
echo =======================================================

:: 1. Backendni tekshirish va tayyorlash
echo [1/3] Backend muhitini tekshirilmoqda...
pushd backend
if not exist .venv (
    echo [!] Virtual muhit topilmadi. Yaratilmoqda...
    python -m venv .venv
)

echo [!] Kutubxonalar o'rnatilmoqda...
.\.venv\Scripts\python -m pip install -q -r requirements.txt

echo [!] Ma'lumotlar bazasi yangilanmoqda...
if exist m39_monitoring.db (
    del m39_monitoring.db
)
.\.venv\Scripts\python -m flask --app app.py init-db
.\.venv\Scripts\python -m flask --app app.py seed-demo
popd

:: 2. Frontendni tekshirish
echo [2/3] Frontend kutubxonalari tekshirilmoqda...
pushd frontend
if not exist node_modules (
    echo [!] node_modules topilmadi. O'rnatilmoqda...
    call npm install
)

:: 3. Ikkalasini birga ishga tushirish
echo [3/3] Serverlar ishga tushirilmoqda...
echo.
echo --- Backend: http://localhost:5001
echo --- Frontend: http://localhost:5173
echo --- Login: admin / admin123
echo.
echo Brauzer avtomatik ochilishi kerak...
echo To'xtatish uchun ushbu oynani yoping yoki Ctrl+C ni bosing.
echo.

npm run dev
popd
pause