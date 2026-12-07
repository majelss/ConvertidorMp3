@echo off
title Convertidor MP3 Local
cd /d "%~dp0"
py -3 convertidor.py
if errorlevel 1 (
  echo.
  echo No se pudo iniciar. Ejecuta primero instalar.bat y revisa FFmpeg.
  pause
)
