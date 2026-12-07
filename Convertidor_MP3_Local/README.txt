CONVERTIDOR A MP3 - WINDOWS
===========================

Qué incluye
-----------
- Interfaz gráfica para Windows.
- Convierte a MP3 el audio de un enlace compatible.
- Calidad seleccionable: 128, 192, 256 o 320 kbps.
- Selección de carpeta de destino.
- Barra de actividad y mensajes de estado.
- Todo el procesamiento se realiza en tu PC.

INSTALACIÓN
-----------
1. Descomprime toda la carpeta en tu PC.
2. Instala Python 3.10 o superior desde:
   https://www.python.org/downloads/windows/
   IMPORTANTE: marca "Add Python to PATH" durante la instalación.
3. Ejecuta instalar.bat.
4. Ejecuta instalar_ffmpeg.bat.
   Si Windows te pide confirmar la instalación, acepta.
5. Cierra las ventanas de terminal que estuvieran abiertas.
6. Ejecuta iniciar.bat.

USO
---
1. Pega el enlace.
2. Elige la calidad MP3.
3. Elige la carpeta de destino.
4. Pulsa "Convertir a MP3".
5. Espera a que termine.

CARPETA PREDETERMINADA
----------------------
La aplicación propone:
 Música\Descargas MP3

REQUISITOS
----------
- Windows 10/11.
- Python 3.10 o superior.
- FFmpeg disponible en PATH.
- Conexión a Internet para obtener el contenido de la fuente.
  La conversión se procesa localmente.

SOLUCIÓN DE PROBLEMAS
---------------------
- "No se encontró FFmpeg": ejecuta instalar_ffmpeg.bat, cierra y vuelve
  a abrir la aplicación.
- "No se encontró Python": instala Python y marca "Add Python to PATH".
- Si yt-dlp deja de funcionar con una fuente, actualiza ejecutando:
  py -3 -m pip install --upgrade yt-dlp

USO RESPONSABLE
---------------
Utiliza la herramienta únicamente con contenido propio, autorizado o
legalmente disponible para descarga. Respeta los derechos de autor y
las condiciones de la plataforma de origen.

El programa no incluye canciones ni ofrece alojamiento remoto.
:D
