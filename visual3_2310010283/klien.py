import sys
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDB import my_cruddb

class klien(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        ui_file = QFile("klien.ui")
        ui_file.open(QFile.ReadOnly)

        loader = QUiLoader()
        self.form = loader.load(ui_file, self)
        ui_file.close()

        self.crud = my_cruddb()

        self.form.btnSimpan.clicked.connect(self.doSimpanKlien)
        self.form.btnUbah.clicked.connect(self.doUbahKlien)
        self.form.btnHapus.clicked.connect(self.doHapusKlien)
        self.form.editCari.textChanged.connect(self.doCariKlien)
        self.form.tabelKlien.itemClicked.connect(self.doTabelKlik)

        self.tampilDataKlien()

    def doSimpanKlien(self):
        if not self.form.editNamaKlien.text().strip():
            QMessageBox.information(None,"Informasi","Nama Klien belum di isi")
            self.form.editNamaKlien.setFocus()
        elif not self.form.editNoTelepon.text().strip():
            QMessageBox.information(None,"Informasi","No Telepon belum di isi")
            self.form.editNoTelepon.setFocus()
        elif not self.form.editAlamat.text().strip():
            QMessageBox.information(None,"Informasi","Alamat belum di isi")
            self.form.editAlamat.setFocus()
        else:
            pesan = QMessageBox.information(None, "Informasi","Simpan Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempNama = self.form.editNamaKlien.text()
                tempTelepon = self.form.editNoTelepon.text()
                tempAlamat = self.form.editAlamat.text()
                self.crud.simpanKlien(tempNama, tempTelepon, tempAlamat)
                self.tampilDataKlien()
            else:
                pass

    def doUbahKlien(self):
        if not self.form.editIdKlien.text().strip():
            QMessageBox.information(None,"Informasi","ID Klien belum di isi. Klik data dari tabel.")
            self.form.editIdKlien.setFocus()
        else:
            pesan = QMessageBox.information(None, "Konfirmasi Ubah","Ubah Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempID = self.form.editIdKlien.text()
                tempNama = self.form.editNamaKlien.text()
                tempTelepon = self.form.editNoTelepon.text()
                tempAlamat = self.form.editAlamat.text()
                self.crud.ubahKlien(tempID, tempNama, tempTelepon, tempAlamat)
                self.tampilDataKlien()
            else:
                pass

    def doHapusKlien(self):
        if not self.form.editIdKlien.text().strip():
            QMessageBox.information(None,"Informasi","ID Klien belum di isi. Klik data dari tabel.")
            self.form.editIdKlien.setFocus()
        else:
            pesan = QMessageBox.information(None, "Konfirmasi Hapus","Hapus Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempID = self.form.editIdKlien.text()
                self.crud.hapusKlien(tempID)
                self.tampilDataKlien()
                QMessageBox.information(None, "Informasi", "Data Berhasil di Hapus")
            else:
                pass

    def tampilDataKlien(self):
        baris = self.crud.dataKlien()
        self.form.tabelKlien.setRowCount(0)
        for r in baris:
            i = self.form.tabelKlien.rowCount()
            self.form.tabelKlien.insertRow(i)
            self.form.tabelKlien.setItem(i,0, QTableWidgetItem(str(r["id_klien"])))
            self.form.tabelKlien.setItem(i,1, QTableWidgetItem(r["nama_klien"]))
            self.form.tabelKlien.setItem(i,2, QTableWidgetItem(r["no_telepon"]))
            self.form.tabelKlien.setItem(i,3, QTableWidgetItem(r["alamat"]))

        self.bersihkanForm()

    def doCariKlien(self):
        cari = self.form.editCari.text()
        baris = self.crud.cariKlien(cari)
        self.form.tabelKlien.setRowCount(0)
        for r in baris:
            i = self.form.tabelKlien.rowCount()
            self.form.tabelKlien.insertRow(i)
            self.form.tabelKlien.setItem(i,0, QTableWidgetItem(str(r["id_klien"])))
            self.form.tabelKlien.setItem(i,1, QTableWidgetItem(r["nama_klien"]))
            self.form.tabelKlien.setItem(i,2, QTableWidgetItem(r["no_telepon"]))
            self.form.tabelKlien.setItem(i,3, QTableWidgetItem(r["alamat"]))

    def bersihkanForm(self):
        self.form.editIdKlien.clear()
        self.form.editNamaKlien.clear()
        self.form.editNoTelepon.clear()
        self.form.editAlamat.clear()

    def doTabelKlik(self, item):
        row = item.row()
        id_klien = self.form.tabelKlien.item(row, 0).text()
        nama_klien = self.form.tabelKlien.item(row, 1).text()
        no_telepon = self.form.tabelKlien.item(row, 2).text()
        alamat = self.form.tabelKlien.item(row, 3).text()

        self.form.editIdKlien.setText(id_klien)
        self.form.editNamaKlien.setText(nama_klien)
        self.form.editNoTelepon.setText(no_telepon)
        self.form.editAlamat.setText(alamat)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = klien()
    widget.show()
    sys.exit(app.exec())
