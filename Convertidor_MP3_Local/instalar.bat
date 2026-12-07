@echo off
title Instalar Convertidor MP3
cd /d "%~dp0"
echo Comprobando Python...
py -3 --version
if errorlevel 1 (
  echo.
  echo No se encontro Python 3.10 o superior.
  echo Instala Python desde https://www.python.org/downloads/windows/
  echo Durante la instalacion marca "Add Python to PATH".
  pause
  exit /b 1
)
echo.
echo Instalando yt-dlp...
py -3 -m pip install --upgrade pip yt-dlp
if errorlevel 1 (
  echo No se pudieron instalar las dependencias.
  pause
  exit /b 1
)
echo.
echo Instalacion completada. Ahora instala FFmpeg con instalar_ffmpeg.bat.
pause
