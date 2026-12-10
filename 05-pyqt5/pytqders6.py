import sys
from PyQt5.QtWidgets import QApplication, QWidget, QTableWidget, QTableWidgetItem, QVBoxLayout


class App(QWidget):
    def __init__(self):
        super().__init__()
        self.title = 'Arda'
        self.sol = 0
        self.ust = 0
        self.en = 300
        self.boy = 200
        self.initUI()

    def initUI(self):
        self.setWindowTitle(self.title)
        self.setGeometry(self.sol, self.ust, self.en, self.boy)

        self.tabloOlustur()

        self.arayuz = QVBoxLayout()
        self.arayuz.addWidget(self.tabloWidget)
        self.setLayout(self.arayuz)

        self.show()

    def tabloOlustur(self):
        self.tabloWidget = QTableWidget()
        self.tabloWidget.setRowCount(4)
        self.tabloWidget.setColumnCount(2)
        self.tabloWidget.setItem(0, 0, QTableWidgetItem("No: 0,0"))
        self.tabloWidget.setItem(0, 1, QTableWidgetItem("No: 0,1"))
        self.tabloWidget.setItem(1, 0, QTableWidgetItem("No: 1,0"))
        self.tabloWidget.setItem(1, 1, QTableWidgetItem("No: 1,1"))
        self.tabloWidget.setItem(2, 0, QTableWidgetItem("No: 2,0"))
        self.tabloWidget.setItem(2, 1, QTableWidgetItem("No: 2,1"))
        self.tabloWidget.setItem(3, 0, QTableWidgetItem("No: 3,0"))
        self.tabloWidget.setItem(3, 1, QTableWidgetItem("No: 3,1"))
        self.tabloWidget.move(0, 0)

        self.tabloWidget.doubleClicked.connect(self.tiklama)

    def tiklama(self):
        for tabloKonum in self.tabloWidget.selectedItems():
            print(tabloKonum.row(), tabloKonum.column(), tabloKonum.text())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    calis = App()
    sys.exit(app.exec_())
