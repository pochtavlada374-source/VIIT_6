from PyQt6.QtWidgets import (
    QMainWindow,
    QLabel,
    QLineEdit,
    QPushButton,
    QListWidget,
    QVBoxLayout,
    QHBoxLayout,
    QWidget,
    QMessageBox,
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.__init_ui()
        self.connect_signals()

    def __init_ui(self):
        self.setWindowTitle("Менеджер задач")
        self.resize(500, 400)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)

        self.label_new_task = QLabel("Новая задача")

        input_layout = QHBoxLayout()
        self.input_task = QLineEdit()
        self.input_task.setPlaceholderText("Название задачи")
        self.button_add = QPushButton("Добавить")
        input_layout.addWidget(self.input_task)
        input_layout.addWidget(self.button_add)

        self.list_tasks = QListWidget()

        buttons_layout = QHBoxLayout()
        self.button_delete = QPushButton("Удалить")
        self.button_clear = QPushButton("Очистить всё")
        buttons_layout.addWidget(self.button_delete)
        buttons_layout.addWidget(self.button_clear)

        self.label_count = QLabel("Количество задач: 0")

        main_layout.addWidget(self.label_new_task)
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.list_tasks)
        main_layout.addLayout(buttons_layout)
        main_layout.addWidget(self.label_count)

    def connect_signals(self):
        self.input_task.returnPressed.connect(self.add_task)
        self.button_add.clicked.connect(self.add_task)
        self.button_delete.clicked.connect(self.delete_task)
        self.button_clear.clicked.connect(self.clear_tasks)

    def update_counter(self):
        count = self.list_tasks.count()
        self.label_count.setText(f"Количество задач: {count}")

    def add_task(self):
        task_text = self.input_task.text().strip()

        if task_text:
            self.list_tasks.addItem(task_text)
            self.input_task.clear()
            self.update_counter()
        else:
            QMessageBox.warning(self, "Ошибка", "Введите название задачи.")

    def delete_task(self):
        current_item = self.list_tasks.currentItem()

        if not current_item:
            QMessageBox.warning(self, "Ошибка", "Выберите задачу для удаления.")
            return

        reply = QMessageBox.question(
            self,
            "Подтверждение",
            f"Удалить задачу «{current_item.text()}»?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )

        if reply == QMessageBox.StandardButton.Yes:
            row = self.list_tasks.row(current_item)
            self.list_tasks.takeItem(row)
            self.update_counter()

    def clear_tasks(self):
        if self.list_tasks.count() == 0:
            QMessageBox.information(self, "Информация", "Список задач уже пуст.")
            return

        reply = QMessageBox.question(
            self,
            "Подтверждение",
            "Удалить все задачи?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )

        if reply == QMessageBox.StandardButton.Yes:
            self.list_tasks.clear()
            self.update_counter()