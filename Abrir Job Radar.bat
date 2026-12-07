@echo off
title Job Radar
cd /d "%~dp0"

if not exist ".venv\Scripts\uvicorn.exe" (
    echo No se encontro el entorno virtual .venv.
    echo Ejecuta primero: python -m venv .venv ^&^& .venv\Scripts\pip install -r requirements.txt
    pause
    exit /b 1
)

powershell -NoProfile -Command "try { $r = Invoke-RestMethod -Uri 'http://127.0.0.1:8000/api/health' -TimeoutSec 1; if ($r.version -eq '0.5.0') { exit 0 } else { exit 2 } } catch { exit 1 }" >nul 2>&1
if %ERRORLEVEL%==0 (
    echo Job Radar v0.5 ya esta en marcha. Abriendo en el navegador...
    start "" "http://127.0.0.1:8000/?v=5"
    exit /b 0
)

if %ERRORLEVEL%==2 (
    echo Actualizando instancia anterior de Job Radar...
    powershell -NoProfile -Command "Get-NetTCPConnection -LocalPort 8000 -State Listen -ErrorAction SilentlyContinue | ForEach-Object { Stop-Process -Id $_.OwningProcess -Force -ErrorAction SilentlyContinue }" >nul 2>&1
    timeout /t 1 /nobreak >nul
)

echo Arrancando Job Radar v0.5... Se abrira automaticamente en tu navegador.
echo (Deja esta ventana minimizada mientras lo usas; cierrala para detenerlo.)
start "" /B powershell -NoProfile -Command "Start-Sleep -Seconds 2; Start-Process 'http://127.0.0.1:8000/?v=5'"
".venv\Scripts\uvicorn.exe" app.main:app --reload --host 127.0.0.1 --port 8000
