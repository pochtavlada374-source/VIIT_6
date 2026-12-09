from PyQt6.QtWidgets import (
    QMainWindow,
    QLabel,
    QLineEdit,
    QPushButton,
    QListWidget,
    QListWidgetItem,
    QVBoxLayout,
    QHBoxLayout,
    QWidget,
    QMessageBox,
    QInputDialog,
)
from PyQt6.QtGui import QFont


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

        # Новые кнопки: Выполнено и Редактировать
        action_layout = QHBoxLayout()
        self.button_done = QPushButton("Выполнено")
        self.button_edit = QPushButton("Редактировать")
        action_layout.addWidget(self.button_done)
        action_layout.addWidget(self.button_edit)

        self.label_count = QLabel("Количество задач: 0")
        self.label_done_count = QLabel("Выполнено: 0")

        main_layout.addWidget(self.label_new_task)
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.list_tasks)
        main_layout.addLayout(buttons_layout)
        main_layout.addLayout(action_layout)
        main_layout.addWidget(self.label_count)
        main_layout.addWidget(self.label_done_count)

    def connect_signals(self):
        self.input_task.returnPressed.connect(self.add_task)
        self.button_add.clicked.connect(self.add_task)
        self.button_delete.clicked.connect(self.delete_task)
        self.button_clear.clicked.connect(self.clear_tasks)
        self.button_done.clicked.connect(self.mark_done)
        self.button_edit.clicked.connect(self.edit_task)

    def update_counter(self):
        total = self.list_tasks.count()
        done = self.count_done_tasks()
        self.label_count.setText(f"Количество задач: {total}")
        self.label_done_count.setText(f"Выполнено: {done}")
        self.update_title(total)

    def count_done_tasks(self):
        count = 0
        for i in range(self.list_tasks.count()):
            item = self.list_tasks.item(i)
            font = item.font()
            if font.strikeOut():
                count += 1
        return count

    def update_title(self, total):
        if total == 0:
            self.setWindowTitle("Менеджер задач")
        else:
            self.setWindowTitle(f"Менеджер задач ({total})")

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

    def mark_done(self):
        current_item = self.list_tasks.currentItem()

        if not current_item:
            QMessageBox.warning(self, "Ошибка", "Выберите задачу для отметки.")
            return

        font = current_item.font()
        font.setStrikeOut(not font.strikeOut())
        current_item.setFont(font)
        self.update_counter()

    def edit_task(self):
        current_item = self.list_tasks.currentItem()

        if not current_item:
            QMessageBox.warning(self, "Ошибка", "Выберите задачу для редактирования.")
            return

        old_text = current_item.text()
        new_text, ok = QInputDialog.getText(
            self,
            "Редактирование задачи",
            "Новое название:",
            text=old_text,
        )

        if ok and new_text.strip():
            current_item.setText(new_text.strip())
        elif ok and not new_text.strip():
            QMessageBox.warning(self, "Ошибка", "Название задачи не может быть пустым.")