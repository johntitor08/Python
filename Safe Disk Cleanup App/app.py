import os
import shutil
import tempfile
import winshell
import time
from pathlib import Path
import tkinter as tk
from tkinter import messagebox

LOG_FILE = Path.home() / "disk_cleanup_log.txt"

def log(message):
    timestamp = time.strftime("[%Y-%m-%d %H:%M:%S]")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{timestamp} {message}\n")

def remove_and_count(path):
    total_freed = 0
    if os.path.exists(path):
        for root, dirs, files in os.walk(path, topdown=False):
            for name in files:
                try:
                    filepath = os.path.join(root, name)
                    size = os.path.getsize(filepath)
                    os.remove(filepath)
                    total_freed += size
                except:
                    continue
            for name in dirs:
                try:
                    os.rmdir(os.path.join(root, name))
                except:
                    pass
    return total_freed

def remove_temp_dirs():
    temp_dirs = [
        tempfile.gettempdir(),
        os.environ.get("TEMP"),
        os.environ.get("TMP")
    ]
    total = 0
    for temp_dir in filter(None, temp_dirs):
        total += remove_and_count(temp_dir)
    return total

def clear_recycle_bin():
    total = 0
    try:
        bin_items = list(winshell.recycle_bin())
        for item in bin_items:
            try:
                size = os.path.getsize(item.filename)
                total += size
            except:
                continue
        winshell.recycle_bin().empty(confirm=False, show_progress=False, sound=False)
    except:
        pass
    return total

def clean_downloads_folder(size_limit_mb=100):
    downloads = Path.home() / "Downloads"
    size_limit = size_limit_mb * 1024 * 1024
    total = 0
    if downloads.exists():
        for f in downloads.glob("*"):
            try:
                if f.is_file() and f.stat().st_size > size_limit:
                    size = f.stat().st_size
                    f.unlink()
                    total += size
            except:
                continue
    return total

def run_cleanup():
    total_freed = 0
    total_freed += remove_temp_dirs()
    total_freed += clear_recycle_bin()
    total_freed += clean_downloads_folder(100)
    freed_mb = round(total_freed / (1024 * 1024), 2)
    log(f"Total space freed: {freed_mb} MB")
    messagebox.showinfo("Temizlik Tamamlandı", f"{freed_mb} MB alan boşaltıldı.\nLog: {LOG_FILE}")

# GUI Arayüz
window = tk.Tk()
window.title("Disk Temizleyici")
window.geometry("300x150")

label = tk.Label(window, text="Disk Temizleyici", font=("Arial", 14))
label.pack(pady=10)

button = tk.Button(window, text="Temizle", command=run_cleanup, font=("Arial", 12), bg="lightblue")
button.pack(pady=10)

window.mainloop()
