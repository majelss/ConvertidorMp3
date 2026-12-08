@echo off
setlocal
title Convertidor MP3 Local
cd /d "%~dp0"

set "PY_CMD="
py -3 -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>nul
if not errorlevel 1 (
  set "PY_CMD=py -3"
) else (
  python -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>nul
  if not errorlevel 1 set "PY_CMD=python"
)

if not defined PY_CMD (
  echo No se encontro Python 3.10 o superior.
  echo Ejecuta primero instalar.bat.
  pause
  exit /b 1
)

%PY_CMD% convertidor.py
if errorlevel 1 (
  echo.
  echo No se pudo iniciar. Ejecuta primero instalar.bat y revisa FFmpeg.
  pause
)
