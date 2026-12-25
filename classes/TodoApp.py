import flet as ft
from flet import Text, Page, TextField, Button, Row, Column, Switch, Image, IconButton
import asyncio 
import json
from pathlib import Path
import os
import random
from datetime import datetime, timedelta
from classes.Task import Task as T


class TodoApp(ft.Column):
    def __init__(self, page, file_path, settings_path):
        
        super().__init__()
        
        def load_settings():
            if os.path.exists(settings_path):
                
                with open(settings_path, "r") as f:                      
                    data = json.load(f)
                if data["mode"] == "light":
                    switch.value = True
                    page.theme_mode = ft.ThemeMode.LIGHT
                else:
                    switch.value = False
                    page.theme_mode = ft.ThemeMode.DARK
            else: theme(page)
        def theme(page):
            
            if switch.value:
                 
                
                page.theme_mode = ft.ThemeMode.LIGHT
                savedata = {"mode": "light"}
                with open(settings_path, "w")  as f:
                    json.dump(savedata, f, indent=4)
                
            else:
                page.theme_mode = ft.ThemeMode.DARK
                savedata = {"mode": "dark"}
                with open(settings_path, "w")  as f:
                    json.dump(savedata, f, indent=4)
            
            
            
        
        task_list = Column()
        self.controls=[
            ]
        
        async def add_task(e):
            if taskinput.value == "":
                error.visible = True
                page.update()
                await asyncio.sleep(4)
                error.visible = False
                page.update()
                return

            newrow = T(taskinput.value, delete_task, save, run_app, None)
            task_list.controls.append(newrow)
            save()
            page.update()
        async def delete_task(task):
            task_list.controls.remove(task)
            save()
            page.update()
        def filter_tabs(e):
            index = int(e.data)
            for row in task_list.controls:
                checkbox = row.controls[0]
                if index == 0:
                    row.visible = True
                elif  index == 1:
                    row.visible = not checkbox.value
                elif index == 2:
                    row.visible = checkbox.value
            page.update()
        
        def save(e=None):
            saved_data = []
            
            
            for row in task_list.controls:
                try:
                    Label = row.controls[0]
                except IndexError:
                    return None
                saved_data.append({"text": row.label.value, "path": row.path, "iconpath": row.icon_path})
            with open(file_path, "w")  as f:
                json.dump(saved_data, f, indent=4)
        async def run_app(task, e):
            os.startfile(task.path)
            page.update()
        def load(e=None):
            if not os.path.exists(file_path):
                return
            with open(file_path, "r") as f:
                
                data = json.load(f)
                for item in data:
                    newrow = T(item["text"],delete_task, save, run_app, item["path"], item["iconpath"] )
                    
            
                    task_list.controls.append(newrow)
                    
        async def switch_views(e=None):
            if page.route =="/":
                await page.push_route('/store')
                logo.content.icon = ft.Icons.ARROW_BACK
                logo.content.update()
            else:
                await page.push_route('/')
                logo.content.icon = ft.Icons.SETTINGS
                logo.content.update()
        Title = Text("Quicklauncher", size=70)
        switch = Switch(label="Dark/Light Mode", value=False, on_change=lambda e: theme(page))
        logo = ft.Container(content=ft.IconButton(icon=ft.Icons.SETTINGS, icon_color=ft.Colors.PRIMARY, height=40, width=40, on_click=switch_views))
        Add = Button(bgcolor='lightblue', content="+", on_click=add_task)
        taskinput = TextField(hint_text="What do you want to task to be?", width=200)
        error = Text(value="No empty tasks!", visible=False, color="red")
        page.alignment=ft.MainAxisAlignment.CENTER
        load()
        load_settings()
        
        home_view = ft.View(
                route="/",
                controls=[
                    ft.SafeArea(
                        
                        ft.Column(
                            alignment = ft.MainAxisAlignment.SPACE_BETWEEN,
                            expand=True,
                            controls=[
                                ft.Row(
                                        controls=[ft.Image(
    src="assets/icon.png",
    width=100,
    height=100,
), Title],
                                        alignment=ft.MainAxisAlignment.CENTER
                                        ),
                                ft.Row(
                                                                controls=[Add, taskinput],
                                                                alignment=ft.MainAxisAlignment.CENTER
                                                            ),
                            task_list,
                            
                            ft.Container(expand=True),
                            logo]
                    ),expand=True),
                    
                    
                ]
            )
        
        
        store_view = ft.View(
            route='/store',
            controls=[
                ft.SafeArea(
                    
                    ft.Column(
                        expand=True,
                        controls=[switch, ft.Container(expand=True),logo]
                ),expand=True)
            ]
            )
        
        def route_change(e):
            page.views.clear()
            if page.route == "/":
                page.views.append(home_view)
            elif page.route == "/store":
                page.views.append(store_view)
            page.update()

        page.on_route_change = route_change
        route_change(None)