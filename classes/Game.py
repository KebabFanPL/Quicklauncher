import flet as ft
from flet import Text, Button, Image




from plyer import filechooser



class Task(ft.Row):
    def __init__(self, text, delete_row, save, run, search, path=None, icon_path=None ):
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
                self.icon_path= "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAGQAAABkCAYAAABw4pVUAAAACXBIWXMAAAsTAAALEwEAmpwYAAAB+ElEQVR4nO3aMW4cMRAFUd5UsCPdPzUkOpYgOPO+IqcL6GCzYn1sNmsNwzAMw+vZh96ftdbbupB98H2utd7XZeioe0b5ig66Z5SvfH9cnX37KLcMsm8Z5fRBPn74/XsdzOmD/PphlKP/KacPsm4b5YZBrhrllkGuGeWmQa4Y5bZBjh/lxkGOHuXWQY4d5eZBjhzl9kGOG+UJgxw1ylMGOWaUJw1yxChPGyQ/yhMHSY/y1EGyozx5kOQopw+y/9N9qO++ZpD1z4/x+APr7Bcff2CdPYM8i617cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvAcXiMF7cIEYvMd3gbk1g+zwzSCrdTPIat0wDMMwrFfyF8Q7TUXca9zfAAAAAElFTkSuQmCC"
        else:
            self.icon_path = icon_path 
        self.alignment=ft.MainAxisAlignment.CENTER
        self.task_delete = delete_row
        self.run = run
        self.searchappps = search
        self.save_ = save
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
        self.save_(self)
    async def app_run(self, e):
        await self.run(self, e)
    async def searchapps(self, e):
        await self.searchappps(self, e)
