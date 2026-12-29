import shutil
import time
from pathlib import Path
from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer

WATCH_FOLDER = Path("fake_downloads")

CATEGORIES = {
    "Images": {".png", ".jpg", ".jpeg", ".gif", ".webp"},
    "Documents": {".pdf", ".docx", ".txt"},
    "Archives": {".zip", ".rar", ".7z"},
    "Installers": {".exe", ".msi"},
}


class DownloadHandler(FileSystemEventHandler):
    def on_created(self, event):

        if event.is_directory:
            return

     
        source = Path(event.src_path)


        if source.suffix.lower() in {".crdownload", ".part", ".tmp"}:
            return

        category = "Other"
        for name, extensions in CATEGORIES.items():
            if source.suffix.lower() in extensions:
                category = name
                break
            
        target_folder = WATCH_FOLDER / category
        target_folder.mkdir(exist_ok=True)


        try:
            shutil.move(str(source), str(target_folder / source.name))
            print(f"Moved {source.name} to {category}")
        except (OSError, shutil.Error) as error:
            print(f"Could not move {source.name}: {error}")
        
       


if __name__ == "__main__":
    observer = Observer()
    observer.schedule(DownloadHandler(), str(WATCH_FOLDER), recursive=False)
    observer.start()
    print(f"Watching {WATCH_FOLDER.resolve()}... Press Ctrl+C to stop.")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()