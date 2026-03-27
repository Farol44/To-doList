import customtkinter as ctk
#from tkinter import ttk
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
        self.task_frame.grid(row=3, column=0, sticky="ew", padx=5, pady=5)
        self.task_frame.grid_columnconfigure(0, weight=1)
        #scrollbar = ttk.Scrollbar(self.task_frame, orient="vertical", command=self.task_frame.yview)
        #scrollbar.grid(row=0, column=1, sticky="nse")
        #self.task_frame.configure(yscrollcommand=scrollbar.set)
        self.entry_title = ctk.CTkEntry(self, placeholder_text="Titre de la tâche", height=22)
        self.entry_title.grid(row=0, column=0, padx=10, pady=5, sticky = "ew")
        self.entry_desc = ctk.CTkEntry(self, placeholder_text="Descrpition de la tâche", height=250)
        self.entry_desc.grid(row=1, column=0, padx=10, pady=5, sticky="ew")
        self.add_button = ctk.CTkButton(self, text="Ajouter Tâche", height=22, command=self.add_task_gui, fg_color="#313131", hover_color="#4B4A4A")
        self.add_button.grid(row=2, column=0, padx=10, pady=5, sticky="ew")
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
                mix = "#313131"
                if_txt = "Undo"
            else:
                mix = "transparent"
                if_txt = "Done"
            row = ctk.CTkFrame(self.task_frame, fg_color=mix)
            row.grid(row=i, column=0, sticky="ew", padx=5, pady=5)
            row.grid_columnconfigure(0, weight=1)
            text_frame = ctk.CTkFrame(row, fg_color="transparent")
            text_frame.grid(row=0, column=0, sticky="ew", padx=5)
            text_frame.grid_columnconfigure(0, weight=1)
            first_line = ctk.CTkFrame(text_frame, fg_color="transparent")
            first_line.grid(row=0, column=0, sticky="ew", padx=5)
            first_line.grid_columnconfigure(0, weight=1)
            title_label = ctk.CTkLabel(first_line, text=task.title.upper(), font=FONT_TITLE, anchor="w", text_color="white")
            title_label.grid(row=0, column=0, sticky="w",pady=5, padx=5)
            btn_size = ctk.CTkFrame(first_line, fg_color="transparent")
            btn_size.grid(row=0, column=1, sticky="ew",pady=5, padx=5)
            toggle_btn = ctk.CTkButton(btn_size, text=if_txt, height=22, fg_color="#313131", hover_color="#4B4A4A",command=lambda t=task.id: self.toggle_task_gui(t))
            toggle_btn.grid(row=0, column=1, sticky="ew",pady=5, padx=5)
            delete_btn = ctk.CTkButton(btn_size, text="X", height=22, fg_color="#8F6D6D", hover_color="#D14747", command=lambda t=task.id: self.delete_task_gui(t))
            delete_btn.grid(row=0, column=21, sticky="ew",pady=5, padx=5)
            desc_label = ctk.CTkLabel(text_frame, text=task.description, font=FONT, anchor="w", text_color="white")
            desc_label.grid(row=1, column=0, sticky="w", padx=10)
            date_str = task.created_at.strftime("%d/%m/%Y %H:%M")
            date_label = ctk.CTkLabel(text_frame, text="Ajouté le : " + date_str, font=FONT_THIN, anchor="center", text_color="white")
            date_label.grid(row=2, column=0, sticky="w", padx=10)
    def toggle_task_gui(self, task_id):
        tooggle_task_completion(task_id)
        self.refresh_tasks()