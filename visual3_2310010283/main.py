import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile

from users import users
from klien import klien
from perkara import perkara
from biayaperkara import biayaperkara
from pembayaran import pembayaran

class HalamanUtama(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        fileformutama = QFile("main.ui")
        fileformutama.open(QFile.ReadOnly)
        formloader = QUiLoader()
        self.formutama = formloader.load(fileformutama, self)
        self.setMenuBar(self.formutama.menuBar())
        self.resize(self.formutama.size())
        self.formutama.actionUsers.triggered.connect(self.bukausers)
        self.formutama.actionKlien.triggered.connect(self.bukaklien)
        self.formutama.actionPerkara.triggered.connect(self.bukaperkara)
        self.formutama.actionBiayaPerkara.triggered.connect(self.bukabiayaperkara)
        self.formutama.actionPembayaran.triggered.connect(self.bukapembayaran)

    def bukausers(self):
        self.formusers = users()
        self.formusers.show()

    def bukaklien(self):
        self.formklien = klien()
        self.formklien.show()

    def bukaperkara(self):
        self.formperkara = perkara()
        self.formperkara.show()

    def bukabiayaperkara(self):
        self.formbiaya = biayaperkara()
        self.formbiaya.show()

    def bukapembayaran(self):
        self.formpembayaran = pembayaran()
        self.formpembayaran.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = HalamanUtama()
    widget.show()
    sys.exit(app.exec())
