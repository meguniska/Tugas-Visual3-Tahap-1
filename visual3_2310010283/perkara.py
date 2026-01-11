import sys
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDB import my_cruddb

class perkara(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        ui_file = QFile("perkara.ui")
        ui_file.open(QFile.ReadOnly)

        loader = QUiLoader()
        self.form = loader.load(ui_file, self)
        ui_file.close()

        self.crud = my_cruddb()

        self.form.btnSimpan.clicked.connect(self.doSimpanPerkara)
        self.form.btnUbah.clicked.connect(self.doUbahPerkara)
        self.form.btnHapus.clicked.connect(self.doHapusPerkara)
        self.form.editCari.textChanged.connect(self.doCariPerkara)
        self.form.tabelPerkara.itemClicked.connect(self.doTabelKlik)

        self.tampilDataPerkara()

    def doSimpanPerkara(self):
        if not self.form.editIdKlien.text().strip():
            QMessageBox.information(None,"Informasi","ID Klien belum di isi")
            self.form.editIdKlien.setFocus()
        elif not self.form.editJudul.text().strip():
            QMessageBox.information(None,"Informasi","Judul belum di isi")
            self.form.editJudul.setFocus()
        elif not self.form.editStatus.text().strip():
            QMessageBox.information(None,"Informasi","Status belum di isi")
            self.form.editStatus.setFocus()
        elif not self.form.editTglMulai.text().strip():
            QMessageBox.information(None,"Informasi","Tgl Mulai belum di isi")
            self.form.editTglMulai.setFocus()
        else:
            pesan = QMessageBox.information(None, "Informasi","Simpan Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempIdKlien = self.form.editIdKlien.text()
                tempJudul = self.form.editJudul.text()
                tempStatus = self.form.editStatus.text()
                tempTglMulai = self.form.editTglMulai.text()
                self.crud.simpanPerkara(tempIdKlien, tempJudul, tempStatus, tempTglMulai)
                self.tampilDataPerkara()
            else:
                pass

    def doUbahPerkara(self):
        if not self.form.editIdPerkara.text().strip():
            QMessageBox.information(None,"Informasi","ID Perkara belum di isi. Klik data dari tabel.")
            self.form.editIdPerkara.setFocus()
        else:
            pesan = QMessageBox.information(None, "Konfirmasi Ubah","Ubah Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempID = self.form.editIdPerkara.text()
                tempIdKlien = self.form.editIdKlien.text()
                tempJudul = self.form.editJudul.text()
                tempStatus = self.form.editStatus.text()
                tempTglMulai = self.form.editTglMulai.text()
                self.crud.ubahPerkara(tempID, tempIdKlien, tempJudul, tempStatus, tempTglMulai)
                self.tampilDataPerkara()
            else:
                pass

    def doHapusPerkara(self):
        if not self.form.editIdPerkara.text().strip():
            QMessageBox.information(None,"Informasi","ID Perkara belum di isi. Klik data dari tabel.")
            self.form.editIdPerkara.setFocus()
        else:
            pesan = QMessageBox.information(None, "Konfirmasi Hapus","Hapus Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempID = self.form.editIdPerkara.text()
                self.crud.hapusPerkara(tempID)
                self.tampilDataPerkara()
                QMessageBox.information(None, "Informasi", "Data Berhasil di Hapus")
            else:
                pass

    def tampilDataPerkara(self):
        baris = self.crud.dataPerkara()
        self.form.tabelPerkara.setRowCount(0)
        for r in baris:
            i = self.form.tabelPerkara.rowCount()
            self.form.tabelPerkara.insertRow(i)
            self.form.tabelPerkara.setItem(i,0, QTableWidgetItem(str(r["id_perkara"])))
            self.form.tabelPerkara.setItem(i,1, QTableWidgetItem(str(r["id_klien"])))
            self.form.tabelPerkara.setItem(i,2, QTableWidgetItem(r["judul"]))
            self.form.tabelPerkara.setItem(i,3, QTableWidgetItem(r["status"]))
            self.form.tabelPerkara.setItem(i,4, QTableWidgetItem(r["tgl_mulai"]))

        self.bersihkanForm()

    def doCariPerkara(self):
        cari = self.form.editCari.text()
        baris = self.crud.cariPerkara(cari)
        self.form.tabelPerkara.setRowCount(0)
        for r in baris:
            i = self.form.tabelPerkara.rowCount()
            self.form.tabelPerkara.insertRow(i)
            self.form.tabelPerkara.setItem(i,0, QTableWidgetItem(str(r["id_perkara"])))
            self.form.tabelPerkara.setItem(i,1, QTableWidgetItem(str(r["id_klien"])))
            self.form.tabelPerkara.setItem(i,2, QTableWidgetItem(r["judul"]))
            self.form.tabelPerkara.setItem(i,3, QTableWidgetItem(r["status"]))
            self.form.tabelPerkara.setItem(i,4, QTableWidgetItem(r["tgl_mulai"]))

    def bersihkanForm(self):
        self.form.editIdPerkara.clear()
        self.form.editIdKlien.clear()
        self.form.editJudul.clear()
        self.form.editStatus.clear()
        self.form.editTglMulai.clear()

    def doTabelKlik(self, item):
        row = item.row()
        id_perkara = self.form.tabelPerkara.item(row, 0).text()
        id_klien = self.form.tabelPerkara.item(row, 1).text()
        judul = self.form.tabelPerkara.item(row, 2).text()
        status = self.form.tabelPerkara.item(row, 3).text()
        tgl_mulai = self.form.tabelPerkara.item(row, 4).text()

        self.form.editIdPerkara.setText(id_perkara)
        self.form.editIdKlien.setText(id_klien)
        self.form.editJudul.setText(judul)
        self.form.editStatus.setText(status)
        self.form.editTglMulai.setText(tgl_mulai)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = perkara()
    widget.show()
    sys.exit(app.exec())
