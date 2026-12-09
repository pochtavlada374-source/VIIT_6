from PyQt6.QtWidgets import QMainWindow


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Установка заголовка окна
        self.setWindowTitle("Менеджер задач")

        # Установка размера окна: ширина 500, высота 400
        self.resize(500, 400)