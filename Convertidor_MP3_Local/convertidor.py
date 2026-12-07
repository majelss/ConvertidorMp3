import os
import queue
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from yt_dlp import YoutubeDL

APP_TITLE = "Convertidor de audio local"

class ConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("700x470")
        self.root.minsize(620, 420)
        self.events = queue.Queue()
        self.worker = None
        self.output_dir = os.path.join(os.path.expanduser("~"), "Music", "Descargas MP3")
        os.makedirs(self.output_dir, exist_ok=True)

        self._build_ui()
        self.root.after(100, self._process_events)

    def _build_ui(self):
        style = ttk.Style()
        try:
            style.theme_use("vista")
        except tk.TclError:
            pass

        outer = ttk.Frame(self.root, padding=22)
        outer.pack(fill="both", expand=True)

        ttk.Label(outer, text="Convertidor a MP3", font=("Segoe UI", 20, "bold")).pack(anchor="w")
        ttk.Label(
            outer,
            text="Guarda como MP3 el audio de enlaces cuyo contenido tengas derecho a descargar.",
            wraplength=640
        ).pack(anchor="w", pady=(5, 18))

        ttk.Label(outer, text="Enlace de video o audio").pack(anchor="w")
        self.url_var = tk.StringVar()
        self.url_entry = ttk.Entry(outer, textvariable=self.url_var)
        self.url_entry.pack(fill="x", pady=(5, 14))
        self.url_entry.focus_set()

        row = ttk.Frame(outer)
        row.pack(fill="x", pady=(0, 14))
        ttk.Label(row, text="Calidad MP3:").pack(side="left")
        self.quality_var = tk.StringVar(value="192")
        quality = ttk.Combobox(row, textvariable=self.quality_var, values=["128", "192", "256", "320"], state="readonly", width=8)
        quality.pack(side="left", padx=(8, 22))
        ttk.Label(row, text="kbps").pack(side="left")

        ttk.Label(outer, text="Carpeta de destino").pack(anchor="w")
        folder_row = ttk.Frame(outer)
        folder_row.pack(fill="x", pady=(5, 15))
        self.folder_var = tk.StringVar(value=self.output_dir)
        ttk.Entry(folder_row, textvariable=self.folder_var, state="readonly").pack(side="left", fill="x", expand=True)
        ttk.Button(folder_row, text="Elegir…", command=self.choose_folder).pack(side="left", padx=(8, 0))

        self.convert_btn = ttk.Button(outer, text="Convertir a MP3", command=self.start_conversion)
        self.convert_btn.pack(anchor="w")

        self.progress = ttk.Progressbar(outer, mode="indeterminate")
        self.progress.pack(fill="x", pady=(18, 8))
        self.status_var = tk.StringVar(value="Listo.")
        ttk.Label(outer, textvariable=self.status_var, wraplength=640).pack(anchor="w")

        ttk.Separator(outer).pack(fill="x", pady=16)
        ttk.Label(
            outer,
            text="Requisito: Python 3.10 o superior y FFmpeg instalado. "
                 "La conversión se ejecuta en este PC; no se utiliza una base de datos ni un servidor propio.",
            wraplength=640
        ).pack(anchor="w")
        ttk.Label(
            outer,
            text="Úsalo solo con contenido propio, autorizado o disponible legalmente para descarga.",
            foreground="#777777",
            wraplength=640
        ).pack(anchor="w", pady=(8, 0))

    def choose_folder(self):
        selected = filedialog.askdirectory(initialdir=self.folder_var.get() or os.path.expanduser("~"))
        if selected:
            self.folder_var.set(selected)

    def start_conversion(self):
        url = self.url_var.get().strip()
        folder = self.folder_var.get().strip()
        if not url:
            messagebox.showwarning("Falta el enlace", "Pega un enlace primero.")
            return
        if not folder or not os.path.isdir(folder):
            messagebox.showwarning("Carpeta no válida", "Selecciona una carpeta de destino válida.")
            return
        if self.worker and self.worker.is_alive():
            return

        self.convert_btn.config(state="disabled")
        self.progress.start(12)
        self.status_var.set("Preparando conversión…")
        self.worker = threading.Thread(
            target=self._download,
            args=(url, folder, self.quality_var.get()),
            daemon=True
        )
        self.worker.start()

    def _download(self, url, folder, quality):
        def hook(data):
            status = data.get("status")
            if status == "downloading":
                percent = data.get("_percent_str", "").strip()
                speed = data.get("_speed_str", "").strip()
                eta = data.get("_eta_str", "").strip()
                self.events.put(("status", f"Descargando… {percent}  {speed}  ETA {eta}"))
            elif status == "finished":
                self.events.put(("status", "Descarga lista. Convirtiendo a MP3…"))

        options = {
            "format": "bestaudio/best",
            "outtmpl": os.path.join(folder, "%(title).180B [%(id)s].%(ext)s"),
            "noplaylist": True,
            "quiet": True,
            "no_warnings": False,
            "progress_hooks": [hook],
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": quality,
            }],
            "postprocessor_args": ["-id3v2_version", "3"],
            "writethumbnail": False,
            "windowsfilenames": True,
            "overwrites": False,
        }
        try:
            with YoutubeDL(options) as ydl:
                info = ydl.extract_info(url, download=True)
                title = info.get("title", "Audio")
            self.events.put(("success", f"Listo: {title}\nRevisa la carpeta seleccionada."))
        except Exception as exc:
            msg = str(exc)
            if "ffmpeg" in msg.lower() or "ffprobe" in msg.lower():
                msg += "\n\nNo se encontró FFmpeg. Ejecuta instalar_ffmpeg.bat y vuelve a abrir el programa."
            self.events.put(("error", msg))

    def _process_events(self):
        try:
            while True:
                kind, message = self.events.get_nowait()
                if kind == "status":
                    self.status_var.set(message)
                elif kind == "success":
                    self.progress.stop()
                    self.convert_btn.config(state="normal")
                    self.status_var.set(message)
                    messagebox.showinfo("Conversión terminada", message)
                elif kind == "error":
                    self.progress.stop()
                    self.convert_btn.config(state="normal")
                    self.status_var.set("No se pudo completar la conversión.")
                    messagebox.showerror("Error", message)
        except queue.Empty:
            pass
        self.root.after(100, self._process_events)

if __name__ == "__main__":
    root = tk.Tk()
    app = ConverterApp(root)
    root.mainloop()
