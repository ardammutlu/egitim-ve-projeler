import sys
import json
import zmq
from PyQt5.QtWidgets import *


class Kutuphane(QWidget):
    def __init__(self):
        super().__init__()
        self.context = zmq.Context()
        self.baglan()
        self.initUI()
        self.listele()

    def baglan(self):
        self.soket = self.context.socket(zmq.REQ)
        self.soket.setsockopt(zmq.RCVTIMEO, 3000)
        self.soket.setsockopt(zmq.LINGER, 0)
        self.soket.connect("tcp://localhost:6789")

    def istek_gonder(self, istek):
        try:
            self.soket.send_string(json.dumps(istek))
            cevap = self.soket.recv_string()
            return json.loads(cevap)
        except zmq.Again:
            self.soket.close()
            self.baglan()
            return {"basarili": False, "hata": "Sunucuya baglanilamadi. Sunucu acik mi?"}

    def initUI(self):
        self.setWindowTitle("Kutuphane Yonetim Sistemi")
        self.setGeometry(200, 200, 650, 450)

        sekmeler = QTabWidget()
        sekmeler.addTab(self.liste_sekmesi(), "Kitaplar")
        sekmeler.addTab(self.ekle_sekmesi(), "Kitap Ekle")
        sekmeler.addTab(self.odunc_sekmesi(), "Odunc / Iade")

        arayuz = QVBoxLayout()
        arayuz.addWidget(sekmeler)
        self.setLayout(arayuz)
        self.show()

    def liste_sekmesi(self):
        sekme = QWidget()
        arayuz = QVBoxLayout()

        arama = QHBoxLayout()
        self.arama_kutusu = QLineEdit()
        self.arama_kutusu.setPlaceholderText("Kitap adi veya yazar")
        ara_butonu = QPushButton("Ara")
        ara_butonu.clicked.connect(self.ara)
        listele_butonu = QPushButton("Tumunu Listele")
        listele_butonu.clicked.connect(self.listele)
        arama.addWidget(self.arama_kutusu)
        arama.addWidget(ara_butonu)
        arama.addWidget(listele_butonu)

        self.tablo = QTableWidget()
        self.tablo.setColumnCount(5)
        self.tablo.setHorizontalHeaderLabels(["Ad", "Yazar", "ISBN", "Adet", "Mevcut"])

        arayuz.addLayout(arama)
        arayuz.addWidget(self.tablo)
        sekme.setLayout(arayuz)
        return sekme

    def ekle_sekmesi(self):
        sekme = QWidget()
        arayuz = QGridLayout()

        self.ad_kutusu = QLineEdit()
        self.yazar_kutusu = QLineEdit()
        self.isbn_kutusu = QLineEdit()
        self.adet_kutusu = QLineEdit()
        ekle_butonu = QPushButton("Ekle")
        ekle_butonu.clicked.connect(self.ekle)

        arayuz.addWidget(QLabel("Kitap Adi:"), 0, 0)
        arayuz.addWidget(self.ad_kutusu, 0, 1)
        arayuz.addWidget(QLabel("Yazar:"), 1, 0)
        arayuz.addWidget(self.yazar_kutusu, 1, 1)
        arayuz.addWidget(QLabel("ISBN:"), 2, 0)
        arayuz.addWidget(self.isbn_kutusu, 2, 1)
        arayuz.addWidget(QLabel("Adet:"), 3, 0)
        arayuz.addWidget(self.adet_kutusu, 3, 1)
        arayuz.addWidget(ekle_butonu, 4, 1)

        sekme.setLayout(arayuz)
        return sekme

    def odunc_sekmesi(self):
        sekme = QWidget()
        arayuz = QGridLayout()

        self.odunc_isbn = QLineEdit()
        self.kullanici_kutusu = QLineEdit()
        odunc_butonu = QPushButton("Odunc Al")
        odunc_butonu.clicked.connect(self.odunc_al)
        iade_butonu = QPushButton("Iade Et")
        iade_butonu.clicked.connect(self.iade_et)

        arayuz.addWidget(QLabel("ISBN:"), 0, 0)
        arayuz.addWidget(self.odunc_isbn, 0, 1)
        arayuz.addWidget(QLabel("Kullanici:"), 1, 0)
        arayuz.addWidget(self.kullanici_kutusu, 1, 1)
        arayuz.addWidget(odunc_butonu, 2, 1)
        arayuz.addWidget(iade_butonu, 3, 1)

        sekme.setLayout(arayuz)
        return sekme

    def tabloyu_doldur(self, kitaplar):
        self.tablo.setRowCount(len(kitaplar))
        for i in range(len(kitaplar)):
            kitap = kitaplar[i]
            self.tablo.setItem(i, 0, QTableWidgetItem(kitap["ad"]))
            self.tablo.setItem(i, 1, QTableWidgetItem(kitap["yazar"]))
            self.tablo.setItem(i, 2, QTableWidgetItem(kitap["isbn"]))
            self.tablo.setItem(i, 3, QTableWidgetItem(str(kitap["adet"])))
            self.tablo.setItem(i, 4, QTableWidgetItem(str(kitap["mevcut"])))

    def mesaj_goster(self, cevap):
        if cevap["basarili"]:
            QMessageBox.information(self, "Basarili", cevap["mesaj"])
        else:
            QMessageBox.warning(self, "Hata", cevap["hata"])

    def listele(self):
        cevap = self.istek_gonder({"islem": "listele"})
        if cevap["basarili"]:
            self.tabloyu_doldur(cevap["kitaplar"])
        else:
            self.mesaj_goster(cevap)

    def ara(self):
        cevap = self.istek_gonder({"islem": "ara", "kelime": self.arama_kutusu.text()})
        if cevap["basarili"]:
            self.tabloyu_doldur(cevap["kitaplar"])
            if len(cevap["kitaplar"]) == 0:
                QMessageBox.information(self, "Arama", "Kitap bulunamadi.")
        else:
            self.mesaj_goster(cevap)

    def ekle(self):
        try:
            adet = int(self.adet_kutusu.text())
        except ValueError:
            QMessageBox.warning(self, "Hata", "Adet sayi olmali.")
            return

        istek = {
            "islem": "ekle",
            "ad": self.ad_kutusu.text(),
            "yazar": self.yazar_kutusu.text(),
            "isbn": self.isbn_kutusu.text(),
            "adet": adet
        }
        cevap = self.istek_gonder(istek)
        self.mesaj_goster(cevap)
        if cevap["basarili"]:
            self.ad_kutusu.clear()
            self.yazar_kutusu.clear()
            self.isbn_kutusu.clear()
            self.adet_kutusu.clear()
            self.listele()

    def odunc_al(self):
        istek = {"islem": "odunc", "isbn": self.odunc_isbn.text(), "kullanici": self.kullanici_kutusu.text()}
        cevap = self.istek_gonder(istek)
        self.mesaj_goster(cevap)
        self.listele()

    def iade_et(self):
        istek = {"islem": "iade", "isbn": self.odunc_isbn.text(), "kullanici": self.kullanici_kutusu.text()}
        cevap = self.istek_gonder(istek)
        self.mesaj_goster(cevap)
        self.listele()


app = QApplication(sys.argv)
pencere = Kutuphane()
sys.exit(app.exec_())
