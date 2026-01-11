import sys
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDB import my_cruddb

class biayaperkara(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        ui_file = QFile("biayaperkara.ui")
        ui_file.open(QFile.ReadOnly)

        loader = QUiLoader()
        self.form = loader.load(ui_file, self)
        ui_file.close()

        self.crud = my_cruddb()

        self.form.btnSimpan.clicked.connect(self.doSimpanBiayaPerkara)
        self.form.btnUbah.clicked.connect(self.doUbahBiayaPerkara)
        self.form.btnHapus.clicked.connect(self.doHapusBiayaPerkara)
        self.form.editCari.textChanged.connect(self.doCarieBiayaPerkara)
        self.form.tabelBiayaPerkara.itemClicked.connect(self.doTabelKlik)

        self.tampilDataBiayaPerkara()

    def doSimpanBiayaPerkara(self):
        if not self.form.editIdPerkara.text().strip():
            QMessageBox.information(None,"Informasi","ID Perkara belum di isi")
            self.form.editIdPerkara.setFocus()
        elif not self.form.editTotalBiaya.text().strip():
            QMessageBox.information(None,"Informasi","Total Biaya belum di isi")
            self.form.editTotalBiaya.setFocus()
        elif not self.form.editSisaPembayaran.text().strip():
            QMessageBox.information(None,"Informasi","Sisa Pembayaran belum di isi")
            self.form.editSisaPembayaran.setFocus()
        elif not self.form.editStatusPembayaran.text().strip():
            QMessageBox.information(None,"Informasi","Status Pembayaran belum di isi")
            self.form.editStatusPembayaran.setFocus()
        else:
            pesan = QMessageBox.information(None, "Informasi","Simpan Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempIdPerkara = self.form.editIdPerkara.text()
                tempTotalBiaya = self.form.editTotalBiaya.text()
                tempSisaPembayaran = self.form.editSisaPembayaran.text()
                tempStatusPembayaran = self.form.editStatusPembayaran.text()
                self.crud.simpanBiayaPerkara(tempIdPerkara, tempTotalBiaya, tempSisaPembayaran, tempStatusPembayaran)
                self.tampilDataBiayaPerkara()
            else:
                pass

    def doUbahBiayaPerkara(self):
        if not self.form.editIdBiaya.text().strip():
            QMessageBox.information(None,"Informasi","ID Biaya belum di isi. Klik data dari tabel.")
            self.form.editIdBiaya.setFocus()
        else:
            pesan = QMessageBox.information(None, "Konfirmasi Ubah","Ubah Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempID = self.form.editIdBiaya.text()
                tempIdPerkara = self.form.editIdPerkara.text()
                tempTotalBiaya = self.form.editTotalBiaya.text()
                tempSisaPembayaran = self.form.editSisaPembayaran.text()
                tempStatusPembayaran = self.form.editStatusPembayaran.text()
                self.crud.ubahBiayaPerkara(tempID, tempIdPerkara, tempTotalBiaya, tempSisaPembayaran, tempStatusPembayaran)
                self.tampilDataBiayaPerkara()
            else:
                pass

    def doHapusBiayaPerkara(self):
        if not self.form.editIdBiaya.text().strip():
            QMessageBox.information(None,"Informasi","ID Biaya belum di isi. Klik data dari tabel.")
            self.form.editIdBiaya.setFocus()
        else:
            pesan = QMessageBox.information(None, "Konfirmasi Hapus","Hapus Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempID = self.form.editIdBiaya.text()
                self.crud.hapusBiayaPerkara(tempID)
                self.tampilDataBiayaPerkara()
                QMessageBox.information(None, "Informasi", "Data Berhasil di Hapus")
            else:
                pass

    def tampilDataBiayaPerkara(self):
        baris = self.crud.dataBiayaPerkara()
        self.form.tabelBiayaPerkara.setRowCount(0)
        for r in baris:
            i = self.form.tabelBiayaPerkara.rowCount()
            self.form.tabelBiayaPerkara.insertRow(i)
            self.form.tabelBiayaPerkara.setItem(i,0, QTableWidgetItem(str(r["id_biaya"])))
            self.form.tabelBiayaPerkara.setItem(i,1, QTableWidgetItem(str(r["id_perkara"])))
            self.form.tabelBiayaPerkara.setItem(i,2, QTableWidgetItem(r["total_biaya"]))
            self.form.tabelBiayaPerkara.setItem(i,3, QTableWidgetItem(r["sisa_pembayaran"]))
            self.form.tabelBiayaPerkara.setItem(i,4, QTableWidgetItem(r["status_pembayaran"]))

        self.bersihkanForm()

    def doCarieBiayaPerkara(self):
        cari = self.form.editCari.text()
        baris = self.crud.cariBiayaPerkara(cari)
        self.form.tabelBiayaPerkara.setRowCount(0)
        for r in baris:
            i = self.form.tabelBiayaPerkara.rowCount()
            self.form.tabelBiayaPerkara.insertRow(i)
            self.form.tabelBiayaPerkara.setItem(i,0, QTableWidgetItem(str(r["id_biaya"])))
            self.form.tabelBiayaPerkara.setItem(i,1, QTableWidgetItem(str(r["id_perkara"])))
            self.form.tabelBiayaPerkara.setItem(i,2, QTableWidgetItem(r["total_biaya"]))
            self.form.tabelBiayaPerkara.setItem(i,3, QTableWidgetItem(r["sisa_pembayaran"]))
            self.form.tabelBiayaPerkara.setItem(i,4, QTableWidgetItem(r["status_pembayaran"]))

    def bersihkanForm(self):
        self.form.editIdBiaya.clear()
        self.form.editIdPerkara.clear()
        self.form.editTotalBiaya.clear()
        self.form.editSisaPembayaran.clear()
        self.form.editStatusPembayaran.clear()

    def doTabelKlik(self, item):
        row = item.row()
        id_biaya = self.form.tabelBiayaPerkara.item(row, 0).text()
        id_perkara = self.form.tabelBiayaPerkara.item(row, 1).text()
        total_biaya = self.form.tabelBiayaPerkara.item(row, 2).text()
        sisa_pembayaran = self.form.tabelBiayaPerkara.item(row, 3).text()
        status_pembayaran = self.form.tabelBiayaPerkara.item(row, 4).text()

        self.form.editIdBiaya.setText(id_biaya)
        self.form.editIdPerkara.setText(id_perkara)
        self.form.editTotalBiaya.setText(total_biaya)
        self.form.editSisaPembayaran.setText(sisa_pembayaran)
        self.form.editStatusPembayaran.setText(status_pembayaran)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = biaya_perkara()
    widget.show()
    sys.exit(app.exec())
