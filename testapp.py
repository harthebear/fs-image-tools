from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton
from PySide6.QtCore import Qt

class AlignedTrichromeWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Aligned Trichrome')
        label = QLabel("Test")
        label.setAlignment(Qt.AlignCenter)
        self.setCentralWidget(label)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.windows = []
        self.setWindowTitle('Hello World Application')

        button = QPushButton('Aligned Trichrome')
        button.clicked.connect(self.open_aligned_trichrome_window)

        self.setCentralWidget(button)

    def open_aligned_trichrome_window(self):
        window = AlignedTrichromeWindow()
        self.windows.append(window)
        window.show()

app = QApplication()
window = MainWindow()
window.show()
app.exec()