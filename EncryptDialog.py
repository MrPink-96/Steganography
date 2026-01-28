from PyQt5.QtWidgets import (QDialog, QTabWidget, QVBoxLayout, QHBoxLayout, QCheckBox, QLabel, QLineEdit,
                             QPushButton, QRadioButton, QFileDialog, QWidget, QTextEdit, QProgressBar)
from PyQt5.QtGui import QIcon, QPixmap
from PyQt5.QtCore import Qt, QThread, pyqtSignal

from PyQt5 import QtCore
import random
import string
import time
import sys
import os

from Shrthand import encode_message_to_binary

def resource_path(relative_path):
    """Получает абсолютный путь к ресурсам."""
    if hasattr(sys, '_MEIPASS'):
        # Запущено из скомпилированного файла
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.dirname(__file__), relative_path)

class EncryptThread(QThread):
    finish_signal = pyqtSignal(float, str)  # Сигнал для передачи времени завершения

    def __init__(self, encrptDlg):
        super().__init__()
        self.encrptDlg = encrptDlg

    def run(self):
        start_time = time.time()

        NotError = encode_message_to_binary(self.encrptDlg)

        elapsed_time = time.time() - start_time
        self.finish_signal.emit(elapsed_time, NotError)


class EncryptDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ImageName = None
        self.TextName = None
        self.SaveFileName = None

        self.setWindowFlags(self.windowFlags() & (~QtCore.Qt.WindowContextHelpButtonHint))

        self.setWindowTitle("Сокрытие сообщения")
        self.setWindowIcon(QIcon(resource_path('icon/sec.png')))
        self.setGeometry(300, 300, 600, 400)

        # Создание вкладок
        self.tabs = QTabWidget()

        # Вкладка для изображения
        self.image_tab = self.create_image_tab()

        # Вкладка для текста/файла
        self.message_tab = self.create_message_tab()

        self.tabs.addTab(self.image_tab, "Изображение")
        self.tabs.addTab(self.message_tab, "Сообщение")

        # Основной layout
        main_layout = QVBoxLayout()
        main_layout.addWidget(self.tabs)

        # Чекбокс для использования пароля
        self.password_checkbox = QCheckBox("Использовать пароль", self)
        self.password_checkbox.stateChanged.connect(self.toggle_password_options)
        main_layout.addWidget(self.password_checkbox)

        # Поле для пароля и кнопка-глаз — скрытые по умолчанию
        self.password_widget = QWidget()
        password_layout = QVBoxLayout()

        # Кнопка для генерации пароля
        self.generate_password_button = QPushButton("Сгенерировать пароль", self)
        self.generate_password_button.clicked.connect(self.generate_password)
        password_layout.addWidget(self.generate_password_button)

        # Поле для ввода пароля и кнопка-глаз
        password_input_layout = QHBoxLayout()
        self.password_input = QLineEdit(self)
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setPlaceholderText("Введите 2 пароля через пробел или сгенерируйте их")
        self.password_button = QPushButton("👁", self)
        self.password_button.setCheckable(True)
        self.password_button.toggled.connect(self.toggle_password_visibility)

        password_input_layout.addWidget(self.password_input)
        password_input_layout.addWidget(self.password_button)

        password_layout.addLayout(password_input_layout)

        self.password_widget.setLayout(password_layout)
        self.password_widget.setVisible(False)  # По умолчанию скрыт

        main_layout.addWidget(self.password_widget)

        # Кнопка для шифрования
        self.encrypt_button = QPushButton("Скрыть", self)
        self.encrypt_button.clicked.connect(self.start_encryption)
        main_layout.addWidget(self.encrypt_button)

        # Прогресс-бар и лейбл времени выполнения
        self.progress_bar = QProgressBar(self)  # Прогресс-бар
        self.progress_bar.setMaximum(1)  # Без анимация
        self.progress_bar.setVisible(False)  # Прогресс-бар будет виден только при запуске шифрования
        main_layout.addWidget(self.progress_bar)

        self.progress_label = QLabel("", self)
        self.progress_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(self.progress_label)

        self.setLayout(main_layout)

    def create_image_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()

        # Радиогруппа для изображения
        self.image_random_radio = QRadioButton("Случайное изображение", self)
        self.image_select_radio = QRadioButton("Выбрать изображение", self)
        self.image_random_radio.setChecked(True)

        self.image_random_radio.toggled.connect(self.clear_image_selection)

        # Лэйбл для отображения имени файла и превью
        self.image_file_label = QLabel("Случайная картинка", self)#QLabel("Файл не выбран", self)
        self.image_preview = QLabel(self)
        self.image_preview.setFixedSize(100, 100)  # Ограничение на размер превью

        layout.addWidget(self.image_random_radio)
        layout.addWidget(self.image_select_radio)
        layout.addWidget(self.image_file_label)
        layout.addWidget(self.image_preview)

        self.image_select_radio.toggled.connect(self.select_image)

        tab.setLayout(layout)
        return tab

    def create_message_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()

        # Радиогруппа для сообщения
        self.message_file_radio = QRadioButton("Файл", self)
        self.message_input_radio = QRadioButton("Ввести текст", self)
        self.message_input_radio.setChecked(True)

        self.message_file_radio.toggled.connect(self.clear_text_selection)

        self.text_input = QTextEdit(self)  # Многострочный ввод текста
        self.text_input.setPlaceholderText("Введите текст здесь")
        self.text_input.setEnabled(True)

        layout.addWidget(self.message_file_radio)
        layout.addWidget(self.message_input_radio)
        layout.addWidget(self.text_input)

        self.message_input_radio.toggled.connect(self.toggle_text_input)

        # Лейбл для отображения имени файла
        self.file_label = QLabel("Файл не выбран", self)
        layout.addWidget(self.file_label)

        # Подключение метода для выбора файла
        self.message_file_radio.toggled.connect(self.select_text_file)

        tab.setLayout(layout)
        return tab

    def toggle_password_options(self):
        # Показать или скрыть виджет пароля в зависимости от состояния чекбокса
        self.password_widget.setVisible(self.password_checkbox.isChecked())

    def toggle_password_visibility(self, checked):
        if checked:
            self.password_input.setEchoMode(QLineEdit.Normal)
        else:
            self.password_input.setEchoMode(QLineEdit.Password)

    def toggle_text_input(self):
        # Включаем поле для ввода текста, если радиокнопка активна
        self.text_input.setEnabled(self.message_input_radio.isChecked())

    def select_image(self):
        if self.image_select_radio.isChecked():
            self.ImageName, _ = QFileDialog.getOpenFileName(self, "Выбрать изображение", "",
                                                            "Images (*.png *.jpg *.jpeg *.bmp)")
            if self.ImageName:
                self.image_file_label.setText(f"Файл: {self.ImageName.split('/')[-1]}")
                self.show_image_preview(self.ImageName)
                self.progress_label.setText(f"")
            else:
                self.image_random_radio.setChecked(True)

    def show_image_preview(self, file_name):
        pixmap = QPixmap(file_name)
        pixmap = pixmap.scaled(self.image_preview.width(), self.image_preview.height())
        self.image_preview.setPixmap(pixmap)

    def clear_image_selection(self):
        if self.image_random_radio.isChecked():
            self.image_file_label.setText("Случайная картинка")
            self.image_preview.clear()

    def select_text_file(self):
        if self.message_file_radio.isChecked():
            self.TextName, _ = QFileDialog.getOpenFileName(self, "Выбрать файл", "", "Text Files (*.*)")
            if self.TextName:
                self.file_label.setText(f"Файл: {self.TextName.split('/')[-1]}")
            else:
                self.message_input_radio.setChecked(True)

    def clear_text_selection(self):
        if self.message_input_radio.isChecked():
            self.file_label.setText("Файл не выбран")

    def generate_password(self):  # Генерация пароля (например, случайный 8-значный пароль)
        length = 8
        letters = string.ascii_letters  # Все буквы (a-z, A-Z)
        digits = string.digits  # Цифры (0-9)
        symbols = string.punctuation  # Специальные символы (!@#$, и т.д.)
        all_characters = letters + digits + symbols
        # Генерирует пароль, выбирая случайные символы из всех доступных
        passwordOne = ''.join(random.choice(all_characters) for _ in range(length))
        passwordTwo = ''.join(random.choice(all_characters) for _ in range(length))
        password = passwordOne + " " + passwordTwo
        self.password_input.setText(password)

    def start_encryption(self):
        self.progress_label.setText("")
        # Открытие диалога для сохранения файла
        if not (self.image_select_radio.isChecked() or self.image_random_radio.isChecked()):
            self.progress_label.setText(f"Изображение не выбрано")
            return  # Ничего не делать, если изображение не выбрано

        if not (self.message_file_radio.isChecked() or self.message_input_radio.isChecked()):
            self.progress_label.setText(f"Сообщение не введено")
            return  # Ничего не делать, если изображение не выбрано

        if self.password_checkbox.isChecked() and (
                self.password_input.text() == "" or len(self.password_input.text().split()) != 2):
            self.progress_label.setText(f"Неправильно введен пароль")
            return

        if self.image_select_radio.isChecked():
            self.SaveFileName, _ = QFileDialog.getSaveFileName(self, "Сохранить изображение",
                                                           f"{self.ImageName.split('.')[0]}_enc.png",
                                                           "PNG Files (*.png *.bmp)")
        else:
            self.SaveFileName, _ = QFileDialog.getSaveFileName(self, "Сохранить изображение",
                                                               f"RandomIm_enc.png",
                                                               "PNG Files (*.png *.bmp)")

        if self.SaveFileName:
            # Запуск шифрования в отдельном потоке
            self.progress_bar.setVisible(True)
            self.progress_bar.setMaximum(0)
            self.progress_label.setText("Выполняется сокрытие...")
            self.encrypt_thread = EncryptThread(self)
            self.encrypt_thread.finish_signal.connect(self.encryption_finished)
            self.encrypt_thread.start()

    def encryption_finished(self, elapsed_time, NF=''):
        # По завершении шифрования
        self.progress_bar.setMaximum(1)  # Остановка анимации полоски прогресса
        self.progress_bar.setVisible(False)
        if NF == '':
            self.progress_label.setText(f"Сокрытие завершено! Время выполнения: {elapsed_time:.2f} секунд")
        else:
            self.progress_label.setText(NF)
