@echo off
setlocal
title Instalar Convertidor MP3
cd /d "%~dp0"

echo ==========================================
echo   Instalador - Convertidor MP3 Local
echo ==========================================
echo.

echo [1/3] Comprobando Python 3.10 o superior...
set "PY_CMD="
py -3 -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>nul
if not errorlevel 1 (
  set "PY_CMD=py -3"
) else (
  python -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>nul
  if not errorlevel 1 set "PY_CMD=python"
)

if not defined PY_CMD (
  echo.
  echo No se encontro Python 3.10 o superior.
  echo Instala Python desde: https://www.python.org/downloads/windows/
  echo IMPORTANTE: marca "Add Python to PATH" durante la instalacion.
  echo.
  pause
  exit /b 1
)

for /f "delims=" %%v in ('%PY_CMD% --version 2^>^&1') do echo [OK] %%v encontrado ^(%PY_CMD%^).
echo.

echo [2/3] Instalando o actualizando yt-dlp...
%PY_CMD% -m pip install --upgrade pip yt-dlp
if errorlevel 1 (
  echo.
  echo Error: no se pudieron instalar las dependencias de Python.
  pause
  exit /b 1
)
echo [OK] Dependencias de Python listas.
echo.

echo [3/3] Comprobando FFmpeg...
where ffmpeg >nul 2>nul
if not errorlevel 1 (
  echo [OK] FFmpeg ya esta instalado y disponible en PATH.
  goto :done
)

where winget >nul 2>nul
if errorlevel 1 (
  echo.
  echo No se encontro winget para instalar FFmpeg automaticamente.
  echo Instala FFmpeg manualmente desde: https://ffmpeg.org/download.html
  echo Asegurate de agregar la carpeta bin de FFmpeg al PATH.
  pause
  exit /b 1
)

echo Instalando FFmpeg con winget...
winget install --id Gyan.FFmpeg -e --accept-package-agreements --accept-source-agreements
if errorlevel 1 (
  echo.
  echo Aviso: winget devolvio un codigo distinto de cero.
  echo Si FFmpeg ya estaba instalado, puedes continuar; de lo contrario,
  echo instalalo desde https://ffmpeg.org/download.html y agregalo al PATH.
  pause
  exit /b 1
)

echo.
echo [OK] FFmpeg instalado. Si es la primera vez que lo instalas,
echo cierra esta ventana para que Windows actualice el PATH.

:done
echo.
echo ==========================================
echo   Instalacion completada
echo ==========================================
echo Ya puedes ejecutar iniciar.bat para abrir el programa.
echo.
pause
