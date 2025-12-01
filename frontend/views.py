import customtkinter as ctk
from frontend.styles import *
from backend.controllers import *
class TodoList(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("To-Do List")
        self.geometry("600x700")
        self.configure(bg=BACKGROUND_COLOR)
        self.grid_columnconfigure(0, weight=1)
        self.task_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.task_frame.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
        self.task_frame.grid_columnconfigure(0, weight=1)
        self.entry_title = ctk.CTkEntry(self, placeholder_text="Titre de la tâche")
        self.entry_title.grid(row=1, column=0, pady=5)
        self.entry_desc = ctk.CTkEntry(self, placeholder_text="Descrpition")
        self.entry_desc.grid(row=2, column=0, pady=5)
        self.add_button = ctk.CTkButton(self, text="Ajouter Tâche", command=self.add_task_gui)
        self.add_button.grid(row=3, column=0, pady=5)
        self.refresh_tasks()
    def add_task_gui(self):
        title = self.entry_title.get()
        desc = self.entry_desc.get()
        if title:
            add_task(title, desc)
            self.entry_title.delete(0, 'end')
            self.entry_desc.delete(0, 'end')
            self.refresh_tasks()
    def delete_task_gui(self, task_id):
        delete_task(task_id)
        self.refresh_tasks()
    def refresh_tasks(self):
        for widget in self.task_frame.winfo_children():
            widget.destroy()
        tasks = get_tasks()
        for i,task in enumerate (tasks):
            if task.completed:
                mix = "lightgreen"
                if_txt = "Undo"
            else:
                mix = "lightpink"
                if_txt = "Done"
            row = ctk.CTkFrame(self.task_frame, fg_color=mix)
            row.grid(row=i, column=0, sticky="ew", padx=5, pady=5)
            row.grid_columnconfigure(0, weight=1)
            text_frame = ctk.CTkFrame(row, fg_color="transparent")
            text_frame.grid(row=0, column=0, sticky="ew", padx=5)
            text_frame.grid_columnconfigure(0, weight=1)
            title_label = ctk.CTkLabel(text_frame, text=task.title.upper(), font=FONT_TITLE, anchor="center", text_color="black")
            title_label.grid(row=0, column=0, sticky="ew",pady=(5,0), padx=25)
            desc_label = ctk.CTkLabel(text_frame, text=task.description, font=FONT, anchor="w", text_color="black")
            desc_label.grid(row=1, column=0, sticky="w", padx=5)
            date_str = task.created_at.strftime("%d/%m/%Y %H:%M")
            date_label = ctk.CTkLabel(text_frame, text="Ajouté le : " + date_str, font=FONT_THIN, anchor="w", text_color="black")
            date_label.grid(row=2, column=0, sticky="e", padx=5)
            toggle_btn = ctk.CTkButton(row, text=if_txt, width=80, command=lambda t=task.id: self.toggle_task_gui(t))
            toggle_btn.grid(row=0, column=1, sticky="ew",pady=5, padx=5)
            delete_btn = ctk.CTkButton(row, text="X", width=40, fg_color="red", command=lambda t=task.id: self.delete_task_gui(t))
            delete_btn.grid(row=0, column=2, sticky="ew",pady=5, padx=5)
    def toggle_task_gui(self, task_id):
        tooggle_task_completion(task_id)
        self.refresh_tasks()