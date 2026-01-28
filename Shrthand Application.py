from PyQt5.QtWidgets import (QApplication, QMainWindow, QLabel, QAction, QMessageBox, QDialog, QVBoxLayout,
                             QWidget, QGridLayout)
from PyQt5.QtGui import QIcon, QPixmap
from PyQt5 import QtCore
import ctypes
import sys
import os

from EncryptDialog import EncryptDialog
from DecryptDialog import DecryptDialog

myappid = 'mycompany.myproduct.subproduct.version'
ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)

def resource_path(relative_path):
    """Получает абсолютный путь к ресурсам."""
    if hasattr(sys, '_MEIPASS'):
        # Запущено из скомпилированного файла
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.dirname(__file__), relative_path)

class CryptoApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.centralWidget = QWidget()
        self.centralWidget.setObjectName("centralWidget")
        self.setCentralWidget(self.centralWidget)

        self.setWindowTitle("Стеганография")
        self.setGeometry(100, 100, 720, 480)
        self.setWindowIcon(QIcon(resource_path('icon/ANO.png')))

        # Устанавливаем картинку в центральное окно
        self.picture = QLabel(self)
        self.picture.setPixmap(QPixmap(resource_path('icon/CATMAIN.jpg')))
        self.picture.setScaledContents(True)

        # Создаем строку меню
        menu_bar = self.menuBar()

        # Меню "Файл"
        file_menu = menu_bar.addMenu("&Файл")
        exit_action = QAction(QIcon(resource_path('icon/exit.png')), "Выход", self)
        exit_action.triggered.connect(self.close_application)
        exit_action.setShortcut("Alt+F4")
        file_menu.addAction(exit_action)

        # Меню "Режим работы"
        mode_menu = menu_bar.addMenu("Режим работы")

        hide_msg_action = QAction(QIcon(resource_path('icon/sec.png')), "Сокрытие сообщения", self)
        hide_msg_action.triggered.connect(self.hide_message_mode)
        hide_msg_action.setShortcut("Alt+F5")
        mode_menu.addAction(hide_msg_action)
        mode_menu.addSeparator()

        extract_msg_action = QAction(QIcon(resource_path('icon/no_sec.png')), "Извлечение сообщения", self)
        extract_msg_action.triggered.connect(self.extract_message_mode)
        extract_msg_action.setShortcut("Alt+F9")
        mode_menu.addAction(extract_msg_action)

        # Меню "Справка"
        help_menu = menu_bar.addMenu("Справка")
        about_action = QAction(QIcon(resource_path('icon/ab.png')), "О программе", self)
        about_action.triggered.connect(self.show_about_dialog)
        about_action.setShortcut("Alt+F1")
        help_menu.addAction(about_action)
        help_menu.addSeparator()

        guide_action = QAction(QIcon(resource_path('icon/help.png')), "Помощь", self)
        guide_action.triggered.connect(self.show_guide_dialog)
        guide_action.setShortcut("Alt+F2")
        help_menu.addAction(guide_action)

        self.layout = QGridLayout(self.centralWidget)
        self.layout.addWidget(self.picture, 0, 0, 4, 1)

    def close_application(self):
        self.close()

    def show_about_dialog(self):
        about_dialog = QMessageBox()
        about_dialog.setWindowIcon(QIcon(resource_path('icon/ab.png')))
        about_dialog.setWindowTitle("О программе")
        about_dialog.setText("Стеганография\nВерсия 1.0\nАкимов Н.В, А-13-21")
        about_dialog.setIcon(QMessageBox.Icon.Information)
        about_dialog.exec()

    def show_guide_dialog(self):
        guide_dialog = QDialog()
        guide_dialog.setWindowFlags(guide_dialog.windowFlags() & (~QtCore.Qt.WindowContextHelpButtonHint))
        guide_dialog.setWindowTitle("Как пользоваться")
        guide_dialog.setWindowIcon(QIcon(resource_path('icon/help.png')))

        guide_text = ("<html><body>"
                "<p>Эта программа предлагает ряд функций, которые можно выбрать в разделе меню 'Режим работы':</p>"
                "<p><b>1. Сокрытие сообщения:</b></p>"
                "<ul>"
                "<li>Ввод сообщения: можно выбрать, откуда его вводить — внутри программы в специальном окне или загрузить файл.</li>"
                "<li>Дополнительные меры безопасности: есть возможность применить пароль для шифрования сообщению.</li>"
                "<li>Генерация или ввод пароля: можно сгенерировать пароль автоматически или ввести его вручную.</li>"
                "<li>Выбор изображения: можно использовать случайную картинку или загрузить свою.</li>"
                "</ul>"
                "<p><b>2. Извлечение сообщения:</b></p>"
                "<ul>"
                "<li>Извлечение скрытого сообщения из изображения: достаточно выбрать фотографию и указать, использовать ли пароль.</li>"
                "<li>Вывод результата: можно сохранить в файл или отобразить в окне программы.</li>"
                "</ul>"
                "</body></html>"
        )

        # Устанавливаем текст в QLabel
        label = QLabel(guide_text, guide_dialog)
        label.setWordWrap(True)

        # Создаем layout для размещения виджетов
        layout = QVBoxLayout()
        layout.addWidget(label)

        guide_dialog.setLayout(layout)

        # Задаем минимальный размер и делаем окно изменяемым
        guide_dialog.setMinimumSize(500, 300)
        guide_dialog.setMaximumSize(700, 450)
        guide_dialog.setSizeGripEnabled(True)

        guide_dialog.exec()

    def hide_message_mode(self):
        dialog = EncryptDialog(self)
        dialog.exec()

    def extract_message_mode(self):
        dialog = DecryptDialog(self)
        dialog.exec()


try:
    if __name__ == "__main__":
        app = QApplication(sys.argv)
        app.setStyle("Fusion")
        window = CryptoApp()
        window.show()
        sys.exit(app.exec())
except Exception as e:
    print("Exception: " + str(e))

