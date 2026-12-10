import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMdiArea, QMdiSubWindow, QTextEdit


class App(QMainWindow):
    sayac = 0

    def __init__(self):
        super().__init__()

        self.mdi = QMdiArea()
        self.setCentralWidget(self.mdi)

        bar = self.menuBar()

        dosya = bar.addMenu("Dosya")
        dosya.addAction("Yeni Pencere")
        dosya.addAction("Pencereleri Büyüt")
        dosya.addAction("Pencereleri Küçült")
        dosya.triggered.connect(self.dosya_action)

        self.setWindowTitle("Pencere İçinde Pencere")
        self.setGeometry(100, 100, 800, 600)
        self.show()

    def dosya_action(self, a):
        print("Islem Yapildi")

        if a.text() == "Yeni Pencere":
            App.sayac += 1
            alt = QMdiSubWindow()
            alt.setWidget(QTextEdit())
            alt.setWindowTitle("AltPencere" + str(App.sayac))
            self.mdi.addSubWindow(alt)
            alt.show()

        if a.text() == "Pencereleri Büyüt":
            self.mdi.tileSubWindows()

        if a.text() == "Pencereleri Küçült":
            self.mdi.cascadeSubWindows()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    calis = App()
    sys.exit(app.exec_())
