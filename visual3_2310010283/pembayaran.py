import sys
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDB import my_cruddb

class pembayaran(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        ui_file = QFile("pembayaran.ui")
        ui_file.open(QFile.ReadOnly)

        loader = QUiLoader()
        self.form = loader.load(ui_file, self)
        ui_file.close()

        self.crud = my_cruddb()

        self.form.btnSimpan.clicked.connect(self.doSimpanPembayaran)
        self.form.btnUbah.clicked.connect(self.doUbahPembayaran)
        self.form.btnHapus.clicked.connect(self.doHapusPembayaran)
        self.form.editCari.textChanged.connect(self.doCariPembayaran)
        self.form.tabelPembayaran.itemClicked.connect(self.doTabelKlik)

        self.tampilDataPembayaran()

    def doSimpanPembayaran(self):
        if not self.form.editIdPerkara.text().strip():
            QMessageBox.information(None,"Informasi","ID Perkara belum di isi")
            self.form.editIdPerkara.setFocus()
        elif not self.form.editTglPembayaran.text().strip():
            QMessageBox.information(None,"Informasi","Tgl Pembayaran belum di isi")
            self.form.editTglPembayaran.setFocus()
        elif not self.form.editJumlahBayar.text().strip():
            QMessageBox.information(None,"Informasi","Jumlah Bayar belum di isi")
            self.form.editJumlahBayar.setFocus()
        elif not self.form.editKeterangan.text().strip():
            QMessageBox.information(None,"Informasi","Keterangan belum di isi")
            self.form.editKeterangan.setFocus()
        else:
            pesan = QMessageBox.information(None, "Informasi","Simpan Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempIdPerkara = self.form.editIdPerkara.text()
                tempTglPembayaran = self.form.editTglPembayaran.text()
                tempJumlahBayar = self.form.editJumlahBayar.text()
                tempKeterangan = self.form.editKeterangan.text()
                self.crud.simpanPembayaran(tempIdPerkara, tempTglPembayaran, tempJumlahBayar, tempKeterangan)
                self.tampilDataPembayaran()
            else:
                pass

    def doUbahPembayaran(self):
        if not self.form.editIdPembayaran.text().strip():
            QMessageBox.information(None,"Informasi","ID Pembayaran belum di isi. Klik data dari tabel.")
            self.form.editIdPembayaran.setFocus()
        else:
            pesan = QMessageBox.information(None, "Konfirmasi Ubah","Ubah Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempID = self.form.editIdPembayaran.text()
                tempIdPerkara = self.form.editIdPerkara.text()
                tempTglPembayaran = self.form.editTglPembayaran.text()
                tempJumlahBayar = self.form.editJumlahBayar.text()
                tempKeterangan = self.form.editKeterangan.text()
                self.crud.ubahPembayaran(tempID, tempIdPerkara, tempTglPembayaran, tempJumlahBayar, tempKeterangan)
                self.tampilDataPembayaran()
            else:
                pass

    def doHapusPembayaran(self):
        if not self.form.editIdPembayaran.text().strip():
            QMessageBox.information(None,"Informasi","ID Pembayaran belum di isi. Klik data dari tabel.")
            self.form.editIdPembayaran.setFocus()
        else:
            pesan = QMessageBox.information(None, "Konfirmasi Hapus","Hapus Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempID = self.form.editIdPembayaran.text()
                self.crud.hapusPembayaran(tempID)
                self.tampilDataPembayaran()
                QMessageBox.information(None, "Informasi", "Data Berhasil di Hapus")
            else:
                pass

    def tampilDataPembayaran(self):
        baris = self.crud.dataPembayaran()
        self.form.tabelPembayaran.setRowCount(0)
        for r in baris:
            i = self.form.tabelPembayaran.rowCount()
            self.form.tabelPembayaran.insertRow(i)
            self.form.tabelPembayaran.setItem(i,0, QTableWidgetItem(str(r["id_pembayaran"])))
            self.form.tabelPembayaran.setItem(i,1, QTableWidgetItem(str(r["id_perkara"])))
            self.form.tabelPembayaran.setItem(i,2, QTableWidgetItem(r["tgl_pembayaran"]))
            self.form.tabelPembayaran.setItem(i,3, QTableWidgetItem(r["jumlah_bayar"]))
            self.form.tabelPembayaran.setItem(i,4, QTableWidgetItem(r["keterangan"]))

        self.bersihkanForm()

    def doCariPembayaran(self):
        cari = self.form.editCari.text()
        baris = self.crud.cariPembayaran(cari)
        self.form.tabelPembayaran.setRowCount(0)
        for r in baris:
            i = self.form.tabelPembayaran.rowCount()
            self.form.tabelPembayaran.insertRow(i)
            self.form.tabelPembayaran.setItem(i,0, QTableWidgetItem(str(r["id_pembayaran"])))
            self.form.tabelPembayaran.setItem(i,1, QTableWidgetItem(str(r["id_perkara"])))
            self.form.tabelPembayaran.setItem(i,2, QTableWidgetItem(r["tgl_pembayaran"]))
            self.form.tabelPembayaran.setItem(i,3, QTableWidgetItem(r["jumlah_bayar"]))
            self.form.tabelPembayaran.setItem(i,4, QTableWidgetItem(r["keterangan"]))

    def bersihkanForm(self):
        self.form.editIdPembayaran.clear()
        self.form.editIdPerkara.clear()
        self.form.editTglPembayaran.clear()
        self.form.editJumlahBayar.clear()
        self.form.editKeterangan.clear()

    def doTabelKlik(self, item):
        row = item.row()
        id_pembayaran = self.form.tabelPembayaran.item(row, 0).text()
        id_perkara = self.form.tabelPembayaran.item(row, 1).text()
        tgl_pembayaran = self.form.tabelPembayaran.item(row, 2).text()
        jumlah_bayar = self.form.tabelPembayaran.item(row, 3).text()
        keterangan = self.form.tabelPembayaran.item(row, 4).text()

        self.form.editIdPembayaran.setText(id_pembayaran)
        self.form.editIdPerkara.setText(id_perkara)
        self.form.editTglPembayaran.setText(tgl_pembayaran)
        self.form.editJumlahBayar.setText(jumlah_bayar)
        self.form.editKeterangan.setText(keterangan)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = pembayaran()
    widget.show()
    sys.exit(app.exec())
