from PyQt6.QtWidgets import QApplication
import sys
from frontend.views_pyqt import TodoList
import backend
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TodoList()
    window.show()
    sys.exit(app.exec())