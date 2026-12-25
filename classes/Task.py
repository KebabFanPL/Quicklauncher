import flet as ft
from flet import Text, Page, TextField, Button, Row, Column, Switch, Image, IconButton
import asyncio 
import json
from pathlib import Path
import os
import random
from flet_notifications import Notifications
from datetime import datetime, timedelta
from plyer import filechooser



class Task(ft.Row):
    def __init__(self, text, delete_task, save_tasks, run, path=None, icon_path=None ):
        super().__init__()
        if not path:
            try:
                paths = filechooser.open_file(title="Select a file", filters=[("Executables", "*.exe"), ("App Shortcut", "*.lnk")])
                self.path = paths[0]
            except IndexError:
                return None
        else: 
            self.path = path
        if not icon_path:
            try:
                iconpaths = filechooser.open_file(title="Select an icon for your app", filters=[("PNG", "*.png"), ("JPEG", "*.jpeg"), ("JPG", "*.jpg")])
                self.icon_path = iconpaths[0]
            except IndexError:
                self.icon_path= "https://img.icons8.com/?size=100&id=11651&format=png&color=000000"
        else:
            self.icon_path = icon_path 
        self.alignment=ft.MainAxisAlignment.CENTER
        self.task_delete = delete_task
        self.run = run
        self.save_tasks = save_tasks
        self.label = Text(text, size=20)
        self.iconimg = Image(src=self.icon_path,
            width=60,
            height=60,)
        self.del_btn = Button(icon=ft.Icons.DELETE, on_click=self.delete_task)
        self.run_btw = Button(icon=ft.Icons.ARROW_LEFT, on_click=self.app_run)
        self.controls=[self.iconimg, self.label,
                        self.run_btw, 
                        self.del_btn, 
                        ]
    async def delete_task(self, e):
        await self.task_delete(self)
    async def app_run(self, e):
        await self.run(self, e)
    async def myasyncronous(self, e):
        await self.save_tasks(self)
