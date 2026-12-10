import sys
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *


def ekran():
    app = QApplication(sys.argv)
    w = QWidget()
    w.setWindowTitle('PyQt5 Ders 8')
    w.setGeometry(100, 100, 300, 400)

    buton1 = QPushButton(w)
    buton1.setText('Bilgilendirme!')
    buton1.move(100, 50)
    buton1.clicked.connect(bilgilendirme)

    w.show()
    sys.exit(app.exec_())


def bilgilendirme():
    msg = QMessageBox()
    msg.setIcon(QMessageBox.Information)

    msg.setText("Bu bir bilgilendirme mesajidir!")
    msg.setInformativeText("Bu ek bilgilendirme iceren yazidir")
    msg.setWindowTitle("Bilgilendirme Kutusu")
    msg.setDetailedText("Detaylar bunlardir:")
    msg.exec_()


if __name__ == '__main__':
    ekran()
