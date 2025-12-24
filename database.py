import sqlite3
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_name="rumahsakit_full.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS pasien (
            id_pasien TEXT PRIMARY KEY, nama TEXT, tgl_lahir TEXT, alamat TEXT, jk TEXT)""")
        
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS petugas (
            id_petugas TEXT PRIMARY KEY, nama TEXT, password TEXT, jabatan TEXT, 
            spesialisasi TEXT, jadwal_praktek TEXT, shift TEXT, akses_brankas INTEGER, nomor_loket INTEGER)""")
        
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS obat (
            kode_obat TEXT PRIMARY KEY, nama_obat TEXT, harga REAL, stok INTEGER)""")

        self.cursor.execute("""CREATE TABLE IF NOT EXISTS pendaftaran (
            no_registrasi TEXT PRIMARY KEY, id_pasien TEXT, tgl_datang TEXT, 
            status TEXT, no_antrean INTEGER)""")

        self.cursor.execute("""CREATE TABLE IF NOT EXISTS pemeriksaan_fisik (
            id_fisik TEXT PRIMARY KEY, no_registrasi TEXT,  
            berat REAL, tinggi REAL, tensi TEXT, suhu REAL)""")

        self.cursor.execute("""CREATE TABLE IF NOT EXISTS rekam_medis (
            id_rm TEXT PRIMARY KEY, no_registrasi TEXT, keluhan TEXT,diagnosa TEXT, 
            tindakan TEXT,resep_obat TEXT, total_biaya_obat REAL)""")

        self.cursor.execute("""CREATE TABLE IF NOT EXISTS tagihan (
            no_tagihan TEXT PRIMARY KEY, no_registrasi TEXT, 
            total_biaya REAL, status_lunas INTEGER)""")

        self.cursor.execute("""CREATE TABLE IF NOT EXISTS pembayaran (
            id_bayar TEXT PRIMARY KEY, no_tagihan TEXT, tgl_bayar TEXT, 
            metode TEXT, jumlah REAL)""")
        
        self.seed_data()
        self.conn.commit()

    def seed_data(self):
        try:
            data_petugas = [
                ('ADM01', 'Lord Bagogo', 'admin123', 'StafPendaftaran', None, None, None, None, 1),
                ('ADM02', 'Hermanto Hasibuan', 'admin1234', 'StafPendaftaran', None, None, None, None, 2),
                ('DOC01', 'Dr. Kiyomasa', 'dokter123', 'Dokter', 'Umum', '08:00-14:00', None, None, None),  
                ('DOC02', 'Dr. Koya', 'dokter1234', 'Dokter', 'Jantung', '09:00-18:00', None, None, None),  
                ('NRS01', 'Sus. Siti', 'suster123', 'Perawat', None, None, 'Pagi', None, None),              
                ('NRS02', 'Sus. Ani', 'suster1234', 'Perawat', None, None, 'Sore', None, None),              
                ('KSR01', 'Nurma Sitonggar', 'kasir123', 'StafKeuangan', None, None, None, 1, None),
                ('KSR02', 'Lala Chaw', 'kasir1234', 'StafKeuangan', None, None, None, 2, None),
            ]
            self.cursor.executemany("INSERT INTO petugas VALUES (?,?,?,?,?,?,?,?,?)", data_petugas)
            
            data_obat = [
                ('OBT01', 'Paracetamol', 5000, 100),
                ('OBT02', 'Amoxicillin', 15000, 50),
                ('OBT03', 'Vitamin C', 2000, 200),
                ('OBT04', 'Vitamin D', 3000, 50),
                ('OBT05', 'Ibuprofen 400mg', 7000, 100),
                ('OBT06', 'Asam Mefenamat', 8000, 75),
                ('OBT07', 'Sanmol Tablet', 4000, 150),
                ('OBT08', 'Bodrex Migra', 3500, 120),
                ('OBT09', 'Promag Tablet', 8500, 100),
                ('OBT10', 'Mylanta Cair', 45000, 30),
                ('OBT11', 'Entrostop', 9000, 80),
                ('OBT12', 'Diapet Kapsul', 5500, 60),
                ('OBT13', 'Insto Tetes Mata', 16000, 40),
                ('OBT14', 'Betadine 30ml', 35000, 25),
                ('OBT15', 'Salonpas Koyo', 12000, 200),
                ('OBT16', 'Tolak Angin Cair', 4500, 300),
                ('OBT17', 'OBH Combi Batuk', 22000, 45),
                ('OBT18', 'Komix Herbal', 2000, 150),
                ('OBT19', 'Sangobion Kapsul', 18000, 60),
                ('OBT20', 'Neuralgin RX', 25000, 50)
            ]
            self.cursor.executemany("INSERT INTO obat VALUES (?,?,?,?)", data_obat)
            self.conn.commit()
        except:
            pass

# Parent Class

class Petugas:
    def __init__(self, id_p, nama, password, jabatan):
        self.id_petugas = id_p
        self.nama = nama
        self.__password = password # Encapsulated methdod
        self.jabatan = jabatan
        self.db = DatabaseManager()

    def login(self, input_pass):
        return input_pass == self.__password # Public Mehtod
    
# End Parent Class

class Pasien:
    def __init__(self, id_pasien, nama, tgl_lahir, alamat, jk):
        self.id_pasien = id_pasien
        self.nama = nama
        self.tgl_lahir = tgl_lahir
        self.alamat = alamat
        self.jk = jk

    def info_pasien(self):
        return f"{self.nama} ({self.jk}) - {self.alamat}"

class StafPendaftaran(Petugas):
    def __init__(self, id_p, nama, password, loket=None): #Polymorphism Method
        super().__init__(id_p, nama, password, "StafPendaftaran")
        self.nomor_loket = loket

    def registrasi_pasien(self, id_p, nama, tgl, alamat, jk):
        no_reg = f"REG{datetime.now().strftime('%H%M%S')}"
        self.db.cursor.execute("SELECT COUNT(*) FROM pendaftaran WHERE tgl_datang = ?", (datetime.now().strftime("%Y-%m-%d"),))
        antrean_ke = (self.db.cursor.fetchone()[0] or 0) + 1

        try:
            self.db.cursor.execute("SELECT * FROM pasien WHERE id_pasien=?", (id_p,))
            pasien_exist = self.db.cursor.fetchone()

            if pasien_exist:
                self.db.cursor.execute("UPDATE pasien SET nama=?, tgl_lahir=?, alamat=?, jk=? WHERE id_pasien=?", 
                                     (nama, tgl, alamat, jk, id_p))
                msg_status = "Pasien Lama (Data Diupdate)"
            else:
                self.db.cursor.execute("INSERT INTO pasien VALUES (?,?,?,?,?)", (id_p, nama, tgl, alamat, jk))
                msg_status = "Pasien Baru"

            self.db.cursor.execute("INSERT INTO pendaftaran VALUES (?,?,?,?,?)", 
                                 (no_reg, id_p, datetime.now().strftime("%Y-%m-%d"), "Antri", antrean_ke))
            
            self.db.conn.commit()
            return f"Sukses! {msg_status} Terdaftar.\nNo Reg: {no_reg} | Antrean: {antrean_ke}"

        except Exception as e:
            return f"Error: {str(e)}"

    def cari_pasien(self, id_p):
        self.db.cursor.execute("SELECT * FROM pasien WHERE id_pasien=?", (id_p,))
        return self.db.cursor.fetchone()

    def update_pasien(self, id_p, nama, tgl, alamat, jk):
        try:
            self.db.cursor.execute("UPDATE pasien SET nama=?, tgl_lahir=?, alamat=?, jk=? WHERE id_pasien=?", 
                                 (nama, tgl, alamat, jk, id_p))
            if self.db.cursor.rowcount > 0:
                self.db.conn.commit()
                return "Sukses! Data Pasien Berhasil Diupdate."
            else:
                return "Error: ID Pasien tidak ditemukan."
        except Exception as e:
            return str(e)
    
    def hapus_semua_data(self):
        try:
            self.db.cursor.execute("DELETE FROM pembayaran")
            self.db.cursor.execute("DELETE FROM tagihan")
            self.db.cursor.execute("DELETE FROM rekam_medis")
            self.db.cursor.execute("DELETE FROM pemeriksaan_fisik")
            self.db.cursor.execute("DELETE FROM pendaftaran")
            self.db.cursor.execute("DELETE FROM pasien")
            self.db.conn.commit()
            return "Sukses! Seluruh data Pasien & Transaksi telah dibersihkan."
        except Exception as e:
            return f"Gagal reset: {e}"
        
    def lihat_antrean_harian(self):
        tgl_skrg = datetime.now().strftime("%Y-%m-%d")
        query = """
            SELECT p.no_antrean, ps.nama, p.status 
            FROM pendaftaran p
            JOIN pasien ps ON p.id_pasien = ps.id_pasien
            WHERE p.tgl_datang = ?
            ORDER BY p.no_antrean ASC
        """
        self.db.cursor.execute(query, (tgl_skrg,))
        return self.db.cursor.fetchall()

class Perawat(Petugas):
    def __init__(self, id_p, nama, password): 
        super().__init__(id_p, nama, password, "Perawat")

    def input_tanda_vital(self, no_reg, bb, tb, tensi, suhu):
        if not no_reg or not bb or not tb or not tensi or not suhu:
            return "Error: Semua kolom wajib diisi!"
        try:
            float(bb)   
            float(tb)   
            float(suhu) 
        except ValueError:
            return "Error: Berat, Tinggi, dan Suhu harus berupa ANGKA (Cth: 65.5)"

        self.db.cursor.execute("SELECT * FROM pendaftaran WHERE no_registrasi=?", (no_reg,))
        data_pendaftaran = self.db.cursor.fetchone()
        if not data_pendaftaran:
            return "Error: No Registrasi TIDAK DITEMUKAN! Pastikan pasien sudah daftar."
        id_fisik = f"FIS{datetime.now().strftime('%H%M%S')}"
        try:
            self.db.cursor.execute("INSERT INTO pemeriksaan_fisik VALUES (?,?,?,?,?,?)", 
                                 (id_fisik, no_reg, bb, tb, tensi, suhu))
            self.db.cursor.execute("UPDATE pendaftaran SET status='Diperiksa Fisik' WHERE no_registrasi=?", (no_reg,))
            self.db.conn.commit()
            return "Sukses! Data Fisik Tersimpan"
        except Exception as e:
            return f"Error Database: {str(e)}"

class Dokter(Petugas):
    def __init__(self, id_p, nama, password, spesialis, jadwal=None):
        super().__init__(id_p, nama, password, "Dokter")
        self.spesialis = spesialis
        self.jadwal_praktek = jadwal

    def cek_obat_tersedia(self, kode):
        self.db.cursor.execute("SELECT nama_obat, stok FROM obat WHERE kode_obat=?", (kode,))
        data = self.db.cursor.fetchone()
        if data: return True, data[0], data[1] 
        else: return False, None, 0

    def periksa_multi_obat(self, no_reg, keluhan, diagnosa, tindakan, list_belanja_obat):
        if not no_reg: return "Error: Nomor Registrasi wajib diisi!"
        self.db.cursor.execute("SELECT * FROM pendaftaran WHERE no_registrasi=?", (no_reg,))
        if not self.db.cursor.fetchone(): return f"Error: No Registrasi '{no_reg}' TIDAK DITEMUKAN!"
        if not list_belanja_obat: return "Error: Belum ada obat yang dimasukkan!"
        total_harga_semua_obat = 0
        list_nama_obat_str = []


        for item in list_belanja_obat:
            kode = item[0]
            qty = int(item[1])
            self.db.cursor.execute("SELECT harga, nama_obat, stok FROM obat WHERE kode_obat=?", (kode,))
            data_obat = self.db.cursor.fetchone()
            if not data_obat: return f"Error: Kode Obat '{kode}' TIDAK DITEMUKAN!"
            harga_satuan = data_obat[0]
            nama_obat = data_obat[1]
            stok_sekarang = data_obat[2]
            if stok_sekarang < qty:
                return f"Error: Stok '{nama_obat}' tidak cukup! (Sisa: {stok_sekarang}, Diminta: {qty})"
            subtotal = harga_satuan * qty
            total_harga_semua_obat += subtotal
            list_nama_obat_str.append(f"{nama_obat} ({qty})")

        resep_full_str = ", ".join(list_nama_obat_str)
        id_rm = f"RM{datetime.now().strftime('%H%M%S')}"
        try:
            self.db.cursor.execute("INSERT INTO rekam_medis VALUES (?,?,?,?,?,?,?)",
                                 (id_rm, no_reg, keluhan, diagnosa, tindakan, resep_full_str, total_harga_semua_obat))
            biaya_jasa = 50000
            grand_total = total_harga_semua_obat + biaya_jasa
            no_tagihan = f"INV{datetime.now().strftime('%H%M%S')}"
            self.db.cursor.execute("INSERT INTO tagihan VALUES (?,?,?,?)", 
                                 (no_tagihan, no_reg, grand_total, "Belum Lunas"))
            for item in list_belanja_obat:
                kode, qty = item[0], int(item[1])
                self.db.cursor.execute("UPDATE obat SET stok = stok - ? WHERE kode_obat = ?", (qty, kode))

            self.db.conn.commit()
            return f"Sukses! Rekam Medis Tersimpan & Stok Berkurang."
        except Exception as e:
            return f"Error DB: {str(e)}"
        
class StafKeuangan(Petugas):
    def __init__(self, id_p, nama, password):
        super().__init__(id_p, nama, password, "StafKeuangan")

    def cek_tagihan(self, no_reg):
        self.db.cursor.execute("SELECT * FROM tagihan WHERE no_registrasi=?", (no_reg,))
        return self.db.cursor.fetchone()

    def proses_bayar(self, no_tagihan, jumlah, metode):
        id_bayar = f"PAY{datetime.now().strftime('%H%M%S')}"
        tgl_sekarang = datetime.now().strftime("%Y-%m-%d")
        try:
            self.db.cursor.execute("INSERT INTO pembayaran VALUES (?,?,?,?,?)",
                                 (id_bayar, no_tagihan, tgl_sekarang, metode, jumlah))
            self.db.cursor.execute("UPDATE tagihan SET status_lunas='Lunas' WHERE no_tagihan=?", (no_tagihan,))
            self.db.cursor.execute("SELECT no_registrasi FROM tagihan WHERE no_tagihan=?", (no_tagihan,))
            data_tagihan = self.db.cursor.fetchone()
            if data_tagihan:
                no_reg_pasien = data_tagihan[0]
                self.db.cursor.execute("UPDATE pendaftaran SET status='Selesai' WHERE no_registrasi=?", (no_reg_pasien,))
            self.db.conn.commit()
            return "Lunas & Struk Dicetak"
            
        except Exception as e:
            return f"Gagal Proses Bayar: {e}"