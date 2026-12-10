import sys
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *


def window():
    app = QApplication(sys.argv)
    ekran = QDialog()

    b1 = QPushButton(ekran)
    b1.setText("Baslat")
    b1.move(20, 20)
    b1.clicked.connect(b1_tiklandi)

    b2 = QPushButton(ekran)
    b2.setText("Durdur")
    b2.move(70, 20)
    b2.clicked.connect(b2_tiklandi)

    ekran.setGeometry(100, 100, 200, 50)
    ekran.setWindowTitle("Arda Mutlu")
    ekran.show()
    sys.exit(app.exec_())


def b1_tiklandi():
    print("Birinci buton Baslat'a tikladik")


def b2_tiklandi():
    print("Ikinci buton Durdur'a tiklandi")


if __name__ == '__main__':
    window()
