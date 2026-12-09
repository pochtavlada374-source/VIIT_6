from PyQt6.QtWidgets import (
    QMainWindow,
    QLabel,
    QLineEdit,
    QPushButton,
    QListWidget,
    QVBoxLayout,
    QWidget,
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Менеджер задач")
        self.resize(500, 400)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout()
        central_widget.setLayout(layout)

        self.label_new_task = QLabel("Новая задача")

        self.input_task = QLineEdit()
        self.input_task.setPlaceholderText("Название задачи")

        self.button_add = QPushButton("Добавить")

        self.list_tasks = QListWidget()

        self.button_delete = QPushButton("Удалить")

        self.button_clear = QPushButton("Очистить всё")

        self.label_count = QLabel("Количество задач: 0")

        layout.addWidget(self.label_new_task)
        layout.addWidget(self.input_task)
        layout.addWidget(self.button_add)
        layout.addWidget(self.list_tasks)
        layout.addWidget(self.button_delete)
        layout.addWidget(self.button_clear)
        layout.addWidget(self.label_count)