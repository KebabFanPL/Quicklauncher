import flet as ft
from flet import Text, Page, TextField, Button, Row, Column, Switch, Image, IconButton
import asyncio 
import json
from pathlib import Path
import os
import random

from datetime import datetime, timedelta
from classes.TodoApp import TodoApp as TD

async def main(page: Page) -> None:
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
    page.window.icon = os.path.abspath("assets/winicon.ico")
    
    
    
    app = TD(page,file_path, sett_path)
    
if __name__ == "__main__":
    ft.run(main, assets_dir="assets")
