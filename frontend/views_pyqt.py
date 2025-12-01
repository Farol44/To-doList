from PyQt6.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QGridLayout, QFrame, QTextEdit
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt
from functools import partial
from frontend.styles import *
from backend.controllers import *
class TodoList(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("To-Do List")
        self.setMinimumSize(600,700)
        self.layout = QGridLayout(self)
        self.setLayout(self.layout)
        self.entry_title = QLineEdit()
        self.entry_title.setPlaceholderText("Titre de la tâche")
        self.layout.addWidget(self.entry_title,0,0)
        self.entry_desc = QTextEdit()
        self.entry_desc.setPlaceholderText("Description de la tâche")
        self.layout.addWidget(self.entry_desc,1,0)
        self.add_button = QPushButton("Ajouter Tâche")
        self.add_button.clicked.connect(self.add_task_gui)
        self.layout.addWidget(self.add_button,2,0)
        self.container = QWidget()
        self.task_frame = QGridLayout(self.container)
        self.container.setLayout(self.task_frame)
        self.layout.addWidget(self.container,3,0)
        self.refresh_tasks()
    def refresh_tasks(self):
        for i in reversed(range(self.task_frame.count())):
            widget = self.task_frame.itemAt(i).widget()
            if widget:
                widget.setParent(None)
        tasks = get_tasks()
        for i,task in enumerate (tasks):
            if task.completed:
                mix = "lightgreen"
                if_txt = "Undo"
            else:
                mix = "lightpink"
                if_txt = "Done"
            row = QFrame()
            row_grid = QGridLayout(row)
            row.setLayout(row_grid)
            self.task_frame.addWidget(row,i,0)
            title_label = QLabel(task.title.upper())
            row_grid.addWidget(title_label,0,0)
            desc_label = QLabel(task.description)
            row_grid.addWidget(desc_label,1,0)
            date_str = task.created_at.strftime("%d/%m/%Y %H:%M")
            date_label = QLabel("Ajouté le : " + date_str)
            row_grid.addWidget(date_label,2,0)
            toggle_btn = QPushButton(if_txt)
            toggle_btn.clicked.connect(partial(self.toggle_task_gui, task.id))
            row_grid.addWidget(toggle_btn,0,1)
            delete_btn = QPushButton("X")
            delete_btn.clicked.connect(partial(self.delete_task_gui, task.id))
            row_grid.addWidget(delete_btn,0,2)
    def toggle_task_gui(self, task_id):
        tooggle_task_completion(task_id)
        self.refresh_tasks()
    def add_task_gui(self):
        title = self.entry_title.text()
        desc = self.entry_desc.toPlainText()
        if title:
            add_task(title, desc)
            self.entry_title.clear()
            self.entry_desc.clear()
            self.refresh_tasks()
    def delete_task_gui(self, task_id):
        delete_task(task_id)
        self.refresh_tasks()