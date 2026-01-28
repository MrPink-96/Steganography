from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QCheckBox, QLabel, QLineEdit, QPushButton,
                             QFileDialog, QWidget, QTextEdit, QProgressBar, QMessageBox,  QRadioButton)
from PyQt5.QtGui import QIcon, QPixmap
from PyQt5.QtCore import QThread, pyqtSignal
from PyQt5 import QtCore
import time
import sys
import os

from Shrthand import decode_message_from_image, password_decode_message_from_image, auto_encoding

def resource_path(relative_path):
    """Получает абсолютный путь к ресурсам."""
    if hasattr(sys, '_MEIPASS'):
        # Запущено из скомпилированного файла
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.dirname(__file__), relative_path)

class DecryptWorker(QThread):
    # Сигнал для обновления UI после завершения
    finished = pyqtSignal(float, list)

    def __init__(self, DcrptDlg):
        super().__init__()
        self.DcrptDlg = DcrptDlg

    def run(self):
        start_time = time.time()

        if self.DcrptDlg.password_checkbox.isChecked():
            result = password_decode_message_from_image(self.DcrptDlg.ImageName, self.DcrptDlg.password_input.text())
        else:
            result = decode_message_from_image(self.DcrptDlg.ImageName)

        end_time = time.time()
        duration = end_time - start_time

        self.finished.emit(duration, result)

class DecryptTextDialog(QDialog):
    def __init__(self, decrypted_text):
        super().__init__()
        self.setWindowFlags(self.windowFlags() & (~QtCore.Qt.WindowContextHelpButtonHint))

        self.setWindowTitle("Извлеченный текст")
        self.setWindowIcon(QIcon(resource_path('icon/no_sec.png')))
        self.setGeometry(400, 300, 400, 300)

        layout = QVBoxLayout()

        self.text_display = QTextEdit(self)
        self.text_display.setPlainText(decrypted_text)
        self.text_display.setReadOnly(True)

        layout.addWidget(self.text_display)

        self.setLayout(layout)

class DecryptDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ImageName = None
        self.SaveFileName = None

        self.setWindowFlags(self.windowFlags() & (~QtCore.Qt.WindowContextHelpButtonHint))

        self.setWindowTitle("Извлечение сообщения")

        self.setWindowIcon(QIcon(resource_path('icon/no_sec.png')))
        self.setGeometry(300, 300, 600, 350)

        # Основной layout
        main_layout = QVBoxLayout()

        # Кнопка для выбора изображения
        self.image_button = QPushButton("Выбрать изображение для извлечения", self)
        self.image_button.clicked.connect(self.select_image)

        self.image_file_label = QLabel("Файл не выбран", self)
        self.image_preview = QLabel(self)
        self.image_preview.setFixedSize(100, 100)

        main_layout.addWidget(self.image_button)
        main_layout.addWidget(self.image_file_label)
        main_layout.addWidget(self.image_preview)

        # Опции для вывода текста
        self.output_to_file_radio = QRadioButton("Сохранить в файл", self)
        self.output_to_screen_radio = QRadioButton("Вывести текст на экран", self)
        self.output_to_screen_radio.setChecked(True)

        main_layout.addWidget(self.output_to_file_radio)
        main_layout.addWidget(self.output_to_screen_radio)

        # Чекбокс для использования пароля
        self.password_checkbox = QCheckBox("Использовать пароль", self)
        self.password_checkbox.stateChanged.connect(self.toggle_password_options)
        main_layout.addWidget(self.password_checkbox)

        # Поле для пароля и кнопка-глаз — скрытые по умолчанию
        self.password_widget = QWidget()
        password_layout = QHBoxLayout()
        self.password_input = QLineEdit(self)
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setPlaceholderText("Введите пароль два пароля через пробел")
        self.password_button = QPushButton("👁", self)
        self.password_button.setCheckable(True)
        self.password_button.toggled.connect(self.toggle_password_visibility)

        password_layout.addWidget(self.password_input)
        password_layout.addWidget(self.password_button)

        self.password_widget.setLayout(password_layout)
        self.password_widget.setVisible(False)

        main_layout.addWidget(self.password_widget)

        # Прогресс бар (анимация процесса расшифрования)
        self.progress_bar = QProgressBar(self)
        self.progress_bar.setMaximum(1)
        self.progress_bar.setVisible(False)
        main_layout.addWidget(self.progress_bar)

        # Кнопка для расшифрования
        self.decrypt_button = QPushButton("Извлечь", self)
        self.decrypt_button.clicked.connect(self.start_decryption)
        main_layout.addWidget(self.decrypt_button)

        # Лейбл для времени выполнения
        self.time_label = QLabel("", self)
        main_layout.addWidget(self.time_label)

        self.setLayout(main_layout)

    def select_image(self):
        self.ImageName, _ = QFileDialog.getOpenFileName(self, "Выбрать изображение", "", "Images (*.png *.bmp)")
        if self.ImageName:
            self.image_file_label.setText(f"Файл: {self.ImageName .split('/')[-1]}")
            self.show_image_preview(self.ImageName)
        self.time_label.setText("")

    def show_image_preview(self, file_name):
        pixmap = QPixmap(file_name)
        pixmap = pixmap.scaled(self.image_preview.width(), self.image_preview.height())
        self.image_preview.setPixmap(pixmap)

    def toggle_password_options(self):
        self.password_widget.setVisible(self.password_checkbox.isChecked())

    def toggle_password_visibility(self, checked):
        if checked:
            self.password_input.setEchoMode(QLineEdit.Normal)
        else:
            self.password_input.setEchoMode(QLineEdit.Password)

    def start_decryption(self):
        self.time_label.setText("")
        # Проверка наличия изображения
        if self.ImageName == None:
            QMessageBox.warning(self, "Ошибка", "Пожалуйста, выберите изображение для извлечения.")
            return

        if self.password_checkbox.isChecked() and (
                self.password_input.text() == "" or len(self.password_input.text().split()) != 2):
            self.time_label.setText(f"Неправильно введен пароль")
            return

        # Показ анимации
        self.progress_bar.setVisible(True)
        self.progress_bar.setMaximum(0)
        self.time_label.setText("Выполняется извлечение...")
        # Запуск расшифрования в отдельном потоке
        self.decrypt_worker = DecryptWorker(self)
        self.decrypt_worker.finished.connect(self.decryption_finished)
        self.decrypt_worker.start()

    def decryption_finished(self, duration, result):
        # Скрытие анимации
        self.progress_bar.setVisible(False)
        self.progress_bar.setMaximum(1)

        if result[0] == True:
            self.time_label.setText(f"Время извлечения: {duration:.2f} сек.")

            self.SaveFileName = str(self.ImageName.split('.')[0])

            decrypted_text = result[1]
            expansion = result[2]

            # Проверка, куда выводить текст
            if self.output_to_screen_radio.isChecked() and (expansion == 'mytxt' or expansion == 'txt'):
                if expansion == 'mytxt':
                    self.show_decrypted_text(decrypted_text)
                else:
                    encoding = auto_encoding(decrypted_text)
                    self.show_decrypted_text(decrypted_text.decode(encoding))
            else:
                if self.output_to_screen_radio.isChecked():
                    about_dialog = QMessageBox()
                    about_dialog.setWindowIcon(QIcon(resource_path('icon/no_sec.png')))
                    about_dialog.setWindowTitle("Предупреждение!")
                    about_dialog.setText(f"Файл с расширением .{expansion} можно только сохранить.")
                    about_dialog.setIcon(QMessageBox.Icon.Information)
                    about_dialog.exec()

                # Сохранение текста в файл
                if expansion == 'mytxt':
                    save_file, _ = QFileDialog.getSaveFileName(self, "Сохранить файл", self.SaveFileName + "_text.txt", "Text Files (*.txt)")
                    if save_file:
                        with open(save_file, 'w', encoding="utf-16") as file:
                            file.write(decrypted_text)
                else:
                    save_file, _ = QFileDialog.getSaveFileName(self, "Сохранить файл", self.SaveFileName + f"_file.{expansion}", f"Files (*.{expansion})")
                    if save_file:
                        with open(save_file, 'wb') as output_file:
                            output_file.write(decrypted_text)
        else:
            self.time_label.setText(result[1])

    def show_decrypted_text(self, decrypted_text):
        # Отдельное окно для отображения расшифрованного текста
        self.text_dialog = DecryptTextDialog(decrypted_text)
        self.text_dialog.exec_()

