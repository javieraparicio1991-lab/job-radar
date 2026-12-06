@echo off
title Job Radar
cd /d "%~dp0"

if not exist ".venv\Scripts\uvicorn.exe" (
    echo No se encontro el entorno virtual .venv.
    echo Ejecuta primero: python -m venv .venv ^&^& .venv\Scripts\pip install -r requirements.txt
    pause
    exit /b 1
)

echo Arrancando Job Radar... Se abrira automaticamente en tu navegador.
echo (Cierra esta ventana cuando termines para detener el servidor.)
start "" /B powershell -NoProfile -Command "Start-Sleep -Seconds 2; Start-Process 'http://127.0.0.1:8000'"
".venv\Scripts\uvicorn.exe" app.main:app --host 127.0.0.1 --port 8000
