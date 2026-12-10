import sys
from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(380, 470)

        font = QtGui.QFont()
        font.setFamily("Ubuntu Condensed")
        font.setPointSize(20)
        font.setBold(True)
        font.setItalic(True)
        font.setWeight(75)

        self.line_sonuc = QtWidgets.QLineEdit(Dialog)
        self.line_sonuc.setGeometry(QtCore.QRect(10, 10, 360, 40))
        self.line_sonuc.setFont(font)
        self.line_sonuc.setLayoutDirection(QtCore.Qt.RightToLeft)
        self.line_sonuc.setAlignment(QtCore.Qt.AlignRight | QtCore.Qt.AlignTrailing | QtCore.Qt.AlignVCenter)
        self.line_sonuc.setReadOnly(True)
        self.line_sonuc.setObjectName("line_sonuc")

        self.gridLayoutWidget = QtWidgets.QWidget(Dialog)
        self.gridLayoutWidget.setGeometry(QtCore.QRect(10, 60, 361, 381))
        self.gridLayoutWidget.setObjectName("gridLayoutWidget")

        self.gridLayout = QtWidgets.QGridLayout(self.gridLayoutWidget)
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.gridLayout.setObjectName("gridLayout")

        font.setPointSize(18)
        self.font = font

        self.btn_parantez_ac = self.butonOlustur("(", 0, 0, self.parantez_ac)
        self.btn_parantez_kapa = self.butonOlustur(")", 0, 1, self.parantez_kapa)
        self.btn_yuzde = self.butonOlustur("%", 0, 2, self.yuzde)
        self.btn_bolme = self.butonOlustur("/", 0, 3, self.bolme)

        self.btn_7 = self.butonOlustur("7", 1, 0, self.tus_7)
        self.btn_8 = self.butonOlustur("8", 1, 1, self.tus_8)
        self.btn_9 = self.butonOlustur("9", 1, 2, self.tus_9)
        self.btn_carpma = self.butonOlustur("x", 1, 3, self.carpma)

        self.btn_4 = self.butonOlustur("4", 2, 0, self.tus_4)
        self.btn_5 = self.butonOlustur("5", 2, 1, self.tus_5)
        self.btn_6 = self.butonOlustur("6", 2, 2, self.tus_6)
        self.btn_topla = self.butonOlustur("+", 2, 3, self.topla)

        self.btn_1 = self.butonOlustur("1", 3, 0, self.tus_1)
        self.btn_2 = self.butonOlustur("2", 3, 1, self.tus_2)
        self.btn_3 = self.butonOlustur("3", 3, 2, self.tus_3)
        self.btn_cikarma = self.butonOlustur("-", 3, 3, self.cikarma)

        self.btn_silme = self.butonOlustur("C", 4, 0, self.silme)
        self.btn_0 = self.butonOlustur("0", 4, 1, self.tus_0)
        self.btn_00 = self.butonOlustur("00", 4, 2, self.tus_00)
        self.btn_esit = self.butonOlustur("=", 4, 3, self.esitlik)

        self.label = QtWidgets.QLabel(Dialog)
        self.label.setGeometry(QtCore.QRect(10, 445, 360, 20))
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setObjectName("label")

        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def butonOlustur(self, yazi, satir, sutun, fonksiyon):
        buton = QtWidgets.QPushButton(self.gridLayoutWidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Fixed)
        buton.setSizePolicy(sizePolicy)
        buton.setMinimumSize(QtCore.QSize(60, 60))
        buton.setSizeIncrement(QtCore.QSize(1, 1))
        buton.setBaseSize(QtCore.QSize(0, 900))
        buton.setFont(self.font)
        buton.setText(yazi)
        buton.clicked.connect(fonksiyon)
        self.gridLayout.addWidget(buton, satir, sutun, 1, 1)
        return buton

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "HesapMakinesi"))
        self.label.setText(_translate("Dialog", "Made by Arda Mutluşahinoğlu"))

    def ekle(self, deger):
        icerik = self.line_sonuc.text()
        if icerik == "Hata":
            icerik = ""
        icerik = icerik + deger
        self.line_sonuc.setText(icerik)

    def topla(self):
        self.ekle("+")

    def cikarma(self):
        self.ekle("-")

    def carpma(self):
        self.ekle("x")

    def bolme(self):
        self.ekle("/")

    def parantez_ac(self):
        self.ekle("(")

    def parantez_kapa(self):
        self.ekle(")")

    def silme(self):
        self.line_sonuc.setText("")

    def esitlik(self):
        icerik = self.line_sonuc.text()
        try:
            if "%" in icerik:
                icerik = icerik.strip("%")
                cevap = float(icerik) / 100
            else:
                cevap = eval(icerik.replace("x", "*"))
            if isinstance(cevap, float) and cevap.is_integer():
                cevap = int(cevap)
            self.line_sonuc.setText(str(cevap))
        except:
            self.line_sonuc.setText("Hata")

    def yuzde(self):
        icerik = self.line_sonuc.text()
        icerik = icerik + "%"
        self.line_sonuc.setText(icerik)

    def tus_0(self):
        self.ekle("0")

    def tus_00(self):
        self.ekle("00")

    def tus_1(self):
        self.ekle("1")

    def tus_2(self):
        self.ekle("2")

    def tus_3(self):
        self.ekle("3")

    def tus_4(self):
        self.ekle("4")

    def tus_5(self):
        self.ekle("5")

    def tus_6(self):
        self.ekle("6")

    def tus_7(self):
        self.ekle("7")

    def tus_8(self):
        self.ekle("8")

    def tus_9(self):
        self.ekle("9")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    Dialog = QtWidgets.QDialog()
    ui = Ui_Dialog()
    ui.setupUi(Dialog)
    Dialog.show()
    sys.exit(app.exec_())
