@echo off
title Job Radar
cd /d "%~dp0"

if not exist ".venv\Scripts\uvicorn.exe" (
    echo No se encontro el entorno virtual .venv.
    echo Ejecuta primero: python -m venv .venv ^&^& .venv\Scripts\pip install -r requirements.txt
    pause
    exit /b 1
)

powershell -NoProfile -Command "try { $r = Invoke-WebRequest -UseBasicParsing -Uri 'http://127.0.0.1:8000/api/health' -TimeoutSec 1; exit 0 } catch { exit 1 }" >nul 2>&1
if %ERRORLEVEL%==0 (
    echo Job Radar ya esta en marcha. Abriendo en el navegador...
    start "" "http://127.0.0.1:8000"
    exit /b 0
)

echo Arrancando Job Radar... Se abrira automaticamente en tu navegador.
echo (Deja esta ventana minimizada mientras lo usas; cierrala para detenerlo.)
start "" /B powershell -NoProfile -Command "Start-Sleep -Seconds 2; Start-Process 'http://127.0.0.1:8000'"
".venv\Scripts\uvicorn.exe" app.main:app --host 127.0.0.1 --port 8000
