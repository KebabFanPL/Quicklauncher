import flet as ft
from pathlib import Path
import os
import sys
import subprocess
from classes.Appmain import TodoApp as TD

async def main(page: ft.Page) -> None:
    try:
        storage_dir = await ft.StoragePaths().get_external_storage_directory()
        file_path = os.path.join(storage_dir, "tasks.json")
        sett_path = os.path.join(storage_dir, "settings.json")
    except ft.FletUnsupportedPlatformException:
        storage_dir = Path(os.getenv("APPDATA")) / "Quicklauncher"
        storage_dir.mkdir(parents=True, exist_ok=True)
        sett_path = os.path.join(storage_dir, "settings.json")
        file_path = storage_dir / "tasks.json"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    
    page.title ="Quicklauncher"
    page.window.icon = os.path.join(getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__))), "assets", "winicon.ico")
    powershell_i = os.path.join(getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__))), "assets", "install.ps1")
    subprocess.Popen([
    "powershell.exe",
    "-NoProfile",
    "-ExecutionPolicy", "Bypass",
    "-WindowStyle", "Hidden",
    "-File", powershell_i,
    "-ExePath", sys.executable
    ], creationflags=subprocess.CREATE_NO_WINDOW)
    
    
    
    app = TD(page,file_path, sett_path)
    
if __name__ == "__main__":
    assets_path = os.path.join(
    getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__))),
    "assets"
    )

    ft.run(main, assets_dir=assets_path)
