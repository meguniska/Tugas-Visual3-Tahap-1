import mysql.connector

class my_cruddb:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host = 'localhost',
            user = 'root',
            password = '',
            database = 'visual3_2310010283'
        )

    def simpanUsers(self, email, password, nama, role):
        alamat = self.conn.cursor()
        alamat.execute("INSERT INTO users (email, password, nama, role) VALUES (%s, %s, %s, %s)", (email, password, nama, role))
        self.conn.commit()
        alamat.close()

    def ubahUsers(self, id_user, email, password, nama, role):
        alamat = self.conn.cursor()
        alamat.execute("UPDATE users SET email=%s, password=%s, nama=%s, role=%s WHERE id_user=%s", (email, password, nama, role, id_user))
        self.conn.commit()
        alamat.close()

    def hapusUsers(self, id_user):
        alamat = self.conn.cursor()
        alamat.execute("DELETE FROM users WHERE id_user=%s", (id_user,))
        self.conn.commit()
        alamat.close()

    def dataUsers(self):
        alamat = self.conn.cursor(dictionary=True)
        alamat.execute("SELECT * FROM users ORDER BY id_user ASC")
        record = alamat.fetchall()
        alamat.close()
        return record

    def cariUsers(self, param):
        sql = "SELECT * FROM users WHERE email LIKE %s OR nama LIKE %s OR role LIKE %s"
        alamat = self.conn.cursor(dictionary=True)
        alamat.execute(sql, [f"%{param}%", f"%{param}%", f"%{param}%"])
        record = alamat.fetchall()
        alamat.close()
        return record

    def simpanKlien(self, id_klien, nama_klien, kontak, alamat_klien, email):
        alamat = self.conn.cursor()
        alamat.execute("INSERT INTO klien (id_klien, nama_klien, kontak, alamat, email) VALUES (%s, %s, %s, %s, %s)", (id_klien, nama_klien, kontak, alamat_klien, email))
        self.conn.commit()
        alamat.close()

    def ubahKlien(self, id_klien, nama_klien, kontak, alamat_klien, email):
        alamat = self.conn.cursor()
        alamat.execute("UPDATE klien SET nama_klien=%s, kontak=%s, alamat=%s, email=%s WHERE id_klien=%s", (nama_klien, kontak, alamat_klien, email, id_klien))
        self.conn.commit()
        alamat.close()

    def hapusKlien(self, id_klien):
        alamat = self.conn.cursor()
        alamat.execute("DELETE FROM klien WHERE id_klien=%s", (id_klien,))
        self.conn.commit()
        alamat.close()

    def dataKlien(self):
        alamat = self.conn.cursor(dictionary = True)
        alamat.execute("SELECT * FROM klien ORDER BY id_klien ASC")
        record = alamat.fetchall()
        alamat.close()
        return record

    def cariKlien(self, param):
        sql = "SELECT * FROM klien WHERE id_klien LIKE %s OR nama_klien LIKE %s OR kontak LIKE %s OR alamat LIKE %s OR email LIKE %s"
        alamat = self.conn.cursor(dictionary = True)
        alamat.execute(sql, [f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%"])
        record = alamat.fetchall()
        alamat.close()
        return record

    def simpanPerkara(self, id_perkara, nama_perkara, deskripsi, status, tanggal):
        alamat = self.conn.cursor()
        alamat.execute("INSERT INTO perkara (id_perkara, nama_perkara, deskripsi, status, tanggal) VALUES (%s, %s, %s, %s, %s)", (id_perkara, nama_perkara, deskripsi, status, tanggal))
        self.conn.commit()
        alamat.close()

    def ubahPerkara(self, id_perkara, nama_perkara, deskripsi, status, tanggal):
        alamat = self.conn.cursor()
        alamat.execute("UPDATE perkara SET nama_perkara=%s, deskripsi=%s, status=%s, tanggal=%s WHERE id_perkara=%s", (nama_perkara, deskripsi, status, tanggal, id_perkara))
        self.conn.commit()
        alamat.close()

    def hapusPerkara(self, id_perkara):
        alamat = self.conn.cursor()
        alamat.execute("DELETE FROM perkara WHERE id_perkara=%s", (id_perkara,))
        self.conn.commit()
        alamat.close()

    def dataPerkara(self):
        alamat = self.conn.cursor(dictionary = True)
        alamat.execute("SELECT * FROM perkara ORDER BY id_perkara ASC")
        record = alamat.fetchall()
        alamat.close()
        return record

    def cariPerkara(self, param):
        sql = "SELECT * FROM perkara WHERE id_perkara LIKE %s OR nama_perkara LIKE %s OR deskripsi LIKE %s OR status LIKE %s OR tanggal LIKE %s"
        alamat = self.conn.cursor(dictionary = True)
        alamat.execute(sql, [f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%"])
        record = alamat.fetchall()
        alamat.close()
        return record

    def simpanBiayaPerkara(self, id_biaya, id_perkara, nama_biaya, jumlah, keterangan):
        alamat = self.conn.cursor()
        alamat.execute("INSERT INTO biaya_perkara (id_biaya, id_perkara, nama_biaya, jumlah, keterangan) VALUES (%s, %s, %s, %s, %s)", (id_biaya, id_perkara, nama_biaya, jumlah, keterangan))
        self.conn.commit()
        alamat.close()

    def ubahBiayaPerkara(self, id_biaya, id_perkara, nama_biaya, jumlah, keterangan):
        alamat = self.conn.cursor()
        alamat.execute("UPDATE biaya_perkara SET id_perkara=%s, nama_biaya=%s, jumlah=%s, keterangan=%s WHERE id_biaya=%s", (id_perkara, nama_biaya, jumlah, keterangan, id_biaya))
        self.conn.commit()
        alamat.close()

    def hapusBiayaPerkara(self, id_biaya):
        alamat = self.conn.cursor()
        alamat.execute("DELETE FROM biaya_perkara WHERE id_biaya=%s", (id_biaya,))
        self.conn.commit()
        alamat.close()

    def dataBiayaPerkara(self):
        alamat = self.conn.cursor(dictionary = True)
        alamat.execute("SELECT * FROM biaya_perkara ORDER BY id_biaya ASC")
        record = alamat.fetchall()
        alamat.close()
        return record

    def cariBiayaPerkara(self, param):
        sql = "SELECT * FROM biaya_perkara WHERE id_biaya LIKE %s OR id_perkara LIKE %s OR nama_biaya LIKE %s OR jumlah LIKE %s OR keterangan LIKE %s"
        alamat = self.conn.cursor(dictionary = True)
        alamat.execute(sql, [f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%"])
        record = alamat.fetchall()
        alamat.close()
        return record

    def simpanPembayaran(self, id_pembayaran, id_perkara, tanggal, jumlah, metode, keterangan):
        alamat = self.conn.cursor()
        alamat.execute("INSERT INTO pembayaran (id_pembayaran, id_perkara, tanggal, jumlah, metode, keterangan) VALUES (%s, %s, %s, %s, %s, %s)", (id_pembayaran, id_perkara, tanggal, jumlah, metode, keterangan))
        self.conn.commit()
        alamat.close()

    def ubahPembayaran(self, id_pembayaran, id_perkara, tanggal, jumlah, metode, keterangan):
        alamat = self.conn.cursor()
        alamat.execute("UPDATE pembayaran SET id_perkara=%s, tanggal=%s, jumlah=%s, metode=%s, keterangan=%s WHERE id_pembayaran=%s", (id_perkara, tanggal, jumlah, metode, keterangan, id_pembayaran))
        self.conn.commit()
        alamat.close()

    def hapusPembayaran(self, id_pembayaran):
        alamat = self.conn.cursor()
        alamat.execute("DELETE FROM pembayaran WHERE id_pembayaran=%s", (id_pembayaran,))
        self.conn.commit()
        alamat.close()

    def dataPembayaran(self):
        alamat = self.conn.cursor(dictionary = True)
        alamat.execute("SELECT * FROM pembayaran ORDER BY id_pembayaran ASC")
        record = alamat.fetchall()
        alamat.close()
        return record

    def cariPembayaran(self, param):
        sql = "SELECT * FROM pembayaran WHERE id_pembayaran LIKE %s OR id_perkara LIKE %s OR tanggal LIKE %s OR jumlah LIKE %s OR metode LIKE %s OR keterangan LIKE %s"
        alamat = self.conn.cursor(dictionary = True)
        alamat.execute(sql, [f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%"])
        record = alamat.fetchall()
        alamat.close()
        return record

