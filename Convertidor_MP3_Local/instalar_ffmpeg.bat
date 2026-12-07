@echo off
title Instalar FFmpeg
where winget >nul 2>nul
if errorlevel 1 (
  echo No se encontro winget.
  echo Instala FFmpeg manualmente desde https://ffmpeg.org/download.html
  echo Asegurate de agregar la carpeta bin de FFmpeg al PATH.
  pause
  exit /b 1
)
winget install --id Gyan.FFmpeg -e --accept-package-agreements --accept-source-agreements
echo.
echo Si FFmpeg se instalo correctamente, cierra esta ventana y abre una nueva.
echo Luego ejecuta iniciar.bat.
pause
