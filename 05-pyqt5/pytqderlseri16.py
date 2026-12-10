import sys
from PyQt5.QtWidgets import QApplication, QWidget, QComboBox, QLabel


class App(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        combo = QComboBox(self)
        combo.addItem("Python")
        combo.addItem("Java")
        combo.addItem("C++")
        combo.addItem("Swift")
        combo.addItem("JavaScript")
        combo.move(50, 50)

        self.label = QLabel(self)
        self.label.move(50, 20)

        combo.activated[str].connect(self.degistirme)

        self.setGeometry(300, 300, 300, 200)
        self.setWindowTitle("ComboBox")
        self.show()

    def degistirme(self, yazi):
        self.label.setText(yazi)
        self.label.adjustSize()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    calis = App()
    sys.exit(app.exec_())
