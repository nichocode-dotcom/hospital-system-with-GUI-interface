import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime
from database import DatabaseManager, StafPendaftaran, Dokter, Perawat, StafKeuangan, Petugas

PRIMARY_COLOR = "#3CB470"       
SECONDARY_COLOR = "#3CB371"     
HOVER_COLOR = "#1E5F3C"         
BG_MAIN = "#F5F7FA"             
WHITE = "#FFFFFF"
TEXT_DARK = "#34495E"           
TEXT_LIGHT = "#7F8C8D"          
DANGER = "#E74C3C"              
WARNING = "#F1C40F"             
SUCCESS = "#2ECC71"             

class AplikasiRSFull:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Informasi Rumah Sakit - HIS Modern v1.0")
        self.root.geometry("950x700") 
        self.root.configure(bg=BG_MAIN)
        self.style = ttk.Style()
        self.style.theme_use('clam') 
        self.style.configure("TFrame", background=BG_MAIN)
        self.style.configure("Card.TFrame", background=WHITE, relief="flat")
        self.style.configure("TLabel", background=WHITE, foreground=TEXT_DARK, font=("Segoe UI", 10))
        self.style.configure("Header.TLabel", background=WHITE, foreground=PRIMARY_COLOR, font=("Segoe UI", 16, "bold"))
        self.style.configure("SubHeader.TLabel", background=WHITE, foreground=TEXT_LIGHT, font=("Segoe UI", 10))
        self.style.configure("TEntry", fieldbackground="#F0F3F4", borderwidth=0, padding=5)
        self.style.configure("Primary.TButton", 
                             background=SECONDARY_COLOR, 
                             foreground=WHITE, 
                             font=("Segoe UI", 10, "bold"), 
                             borderwidth=0, 
                             focuscolor="none")
        self.style.map("Primary.TButton", background=[('active', HOVER_COLOR)])

        self.style.configure("Danger.TButton", 
                             background=DANGER, 
                             foreground=WHITE, 
                             font=("Segoe UI", 9, "bold"), 
                             borderwidth=0)
        
        self.style.configure("Success.TButton", 
                             background=SUCCESS, 
                             foreground=WHITE, 
                             font=("Segoe UI", 9, "bold"), 
                             borderwidth=0)

        self.db = DatabaseManager()
        self.user = None
        self.login_screen()

    def clear(self):
        for w in self.root.winfo_children(): w.destroy()
        
    def login_screen(self):
        self.clear()
        self.root.configure(bg=BG_MAIN)
        main_frame = tk.Frame(self.root, bg=BG_MAIN)
        main_frame.place(relx=0.5, rely=0.5, anchor="center")
        left_deco = tk.Frame(main_frame, bg=PRIMARY_COLOR, width=300, height=450)
        left_deco.pack(side="left", fill="both")
        left_deco.pack_propagate(False)
        tk.Label(left_deco, text="HOSPITAL\nINFORMATION\nSYSTEM", font=("Segoe UI", 24, "bold"), bg=PRIMARY_COLOR, fg=WHITE, justify="left").place(relx=0.1, rely=0.2)
        tk.Label(left_deco, text="Efisien. Cepat. Terpercaya.", font=("Segoe UI", 10), bg=PRIMARY_COLOR, fg="#E8F8F5").place(relx=0.1, rely=0.55)
        right_form = tk.Frame(main_frame, bg=WHITE, width=350, height=450, padx=40, pady=40)
        right_form.pack(side="right", fill="both")
        right_form.pack_propagate(False)
        tk.Label(right_form, text="Selamat Datang", font=("Segoe UI", 18, "bold"), bg=WHITE, fg=TEXT_DARK).pack(anchor="w", pady=(10, 5))
        tk.Label(right_form, text="Silakan login akun petugas", font=("Segoe UI", 9), bg=WHITE, fg=TEXT_LIGHT).pack(anchor="w", pady=(0, 30))
        tk.Label(right_form, text="ID PETUGAS", font=("Segoe UI", 8, "bold"), bg=WHITE, fg=TEXT_LIGHT).pack(anchor="w")
        ent_id = ttk.Entry(right_form, font=("Segoe UI", 11), width=30)
        ent_id.pack(fill="x", pady=(5, 15))
        tk.Label(right_form, text="PASSWORD", font=("Segoe UI", 8, "bold"), bg=WHITE, fg=TEXT_LIGHT).pack(anchor="w")
        ent_pass = ttk.Entry(right_form, show="•", font=("Segoe UI", 11), width=30)
        ent_pass.pack(fill="x", pady=(5, 20))
        
        def aksi_login():
            uid = ent_id.get()
            pwd = ent_pass.get()
            self.db.cursor.execute("SELECT * FROM petugas WHERE id_petugas=?", (uid,))
            data = self.db.cursor.fetchone()
            
            if data:
                jabatan = data[3]
                if jabatan == 'StafPendaftaran': self.user = StafPendaftaran(data[0], data[1], data[2], data[8])
                elif jabatan == 'Dokter': self.user = Dokter(data[0], data[1], data[2], data[4], data[5])
                elif jabatan == 'Perawat': self.user = Perawat(data[0], data[1], data[2])
                elif jabatan == 'StafKeuangan': self.user = StafKeuangan(data[0], data[1], data[2])
                
                if self.user.login(pwd): self.dashboard()
                else: messagebox.showerror("Login Gagal", "Password Salah")
            else: messagebox.showerror("Login Gagal", "ID Petugas Tidak Ditemukan")

        ttk.Button(right_form, text="LOGIN SYSTEM", style="Primary.TButton", command=aksi_login).pack(fill="x", pady=10)
        tk.Label(right_form, text="v1.0 • Bagogo Production", font=("Segoe UI", 7), bg=WHITE, fg="#BDC3C7").pack(side="bottom")

    def dashboard(self):
        self.clear()
        sidebar = tk.Frame(self.root, bg=PRIMARY_COLOR, width=220)
        sidebar.pack(side="left", fill="y")
        profile_frame = tk.Frame(sidebar, bg=PRIMARY_COLOR, pady=30, padx=15)
        profile_frame.pack(fill="x")
        tk.Label(profile_frame, text=self.user.nama[:15], font=("Segoe UI", 12, "bold"), bg=PRIMARY_COLOR, fg=WHITE).pack(anchor="w")
        tk.Label(profile_frame, text=self.user.jabatan, font=("Segoe UI", 9), bg=PRIMARY_COLOR, fg="#A9DFBF").pack(anchor="w")
        tk.Frame(sidebar, bg=HOVER_COLOR, height=2).pack(fill="x", padx=15, pady=10)
        btn_menu = tk.Label(sidebar, text="  ●  Dashboard Utama", bg=HOVER_COLOR, fg=WHITE, font=("Segoe UI", 10), anchor="w", padx=20, pady=10)
        btn_menu.pack(fill="x", pady=5)
        logout_frame = tk.Frame(sidebar, bg=PRIMARY_COLOR, pady=20)
        logout_frame.pack(side="bottom", fill="x")
        ttk.Button(logout_frame, text="LOGOUT", style="Danger.TButton", command=self.login_screen).pack(padx=20, fill="x")
        main_area = tk.Frame(self.root, bg=BG_MAIN)
        main_area.pack(side="right", fill="both", expand=True)
        header = tk.Frame(main_area, bg=WHITE, height=60, padx=30)
        header.pack(fill="x")
        tk.Label(header, text=f"Panel Kontrol {self.user.jabatan}", font=("Segoe UI", 14, "bold"), bg=WHITE, fg=TEXT_DARK).pack(side="left", pady=15)
        tk.Label(header, text=datetime.now().strftime("%A, %d %B %Y"), font=("Segoe UI", 10), bg=WHITE, fg=TEXT_LIGHT).pack(side="right", pady=15)
        content_frame = tk.Frame(main_area, bg=BG_MAIN, padx=30, pady=30)
        content_frame.pack(fill="both", expand=True)
        
        if isinstance(self.user, StafPendaftaran): self.menu_admin(content_frame)
        elif isinstance(self.user, Perawat): self.menu_perawat(content_frame)
        elif isinstance(self.user, Dokter): self.menu_dokter(content_frame)
        elif isinstance(self.user, StafKeuangan): self.menu_kasir(content_frame)

    def menu_admin(self, parent):
        card = ttk.Frame(parent, style="Card.TFrame", padding=25)
        card.pack(fill="both", expand=True)
        ttk.Label(card, text="Form Pendaftaran Pasien", style="Header.TLabel").grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 20))
        left_col = tk.Frame(card, bg=WHITE)
        left_col.grid(row=1, column=0, sticky="nsw", padx=(0, 30))
        entries = {}
        fields = ['ID Pasien (KTP)', 'Nama', 'Tgl Lahir', 'Alamat']
        
        for i, field in enumerate(fields):
            tk.Label(left_col, text=field.upper(), font=("Segoe UI", 8, "bold"), bg=WHITE, fg=TEXT_LIGHT).pack(anchor="w", pady=(10,0))
            ent = ttk.Entry(left_col, width=40, font=("Segoe UI", 10))
            ent.pack(fill="x", pady=5, ipady=3)
            entries[field] = ent
            
        tk.Label(left_col, text="JENIS KELAMIN", font=("Segoe UI", 8, "bold"), bg=WHITE, fg=TEXT_LIGHT).pack(anchor="w", pady=(10,0))
        combo_jk = ttk.Combobox(left_col, values=["Laki-laki", "Perempuan"], state="readonly", font=("Segoe UI", 10))
        combo_jk.pack(fill="x", pady=5, ipady=3)
        entries['JK'] = combo_jk
        right_col = tk.Frame(card, bg=WHITE)
        right_col.grid(row=1, column=1, sticky="nsew")
        tk.Label(right_col, text="Aksi Cepat", font=("Segoe UI", 10, "bold"), bg=WHITE).pack(anchor="w", pady=(10, 10))
        btn_grid = tk.Frame(right_col, bg=WHITE)
        btn_grid.pack(fill="x")
        
        def kosongkan_form():
            for key in fields: entries[key].delete(0, 'end')
            combo_jk.set(''); entries['ID Pasien (KTP)'].focus()
            
        def cari_data():
            id_p = entries['ID Pasien (KTP)'].get()
            data = self.user.cari_pasien(id_p) 
            if data:
                entries['Nama'].delete(0, 'end'); entries['Nama'].insert(0, data[1])
                entries['Tgl Lahir'].delete(0, 'end'); entries['Tgl Lahir'].insert(0, data[2])
                entries['Alamat'].delete(0, 'end'); entries['Alamat'].insert(0, data[3])
                combo_jk.set(data[4]) 
                messagebox.showinfo("Ditemukan", "Data pasien ditemukan.")
            else: messagebox.showwarning("Info", "Pasien belum terdaftar.")
            
        def simpan_baru():
            id_ktp = entries['ID Pasien (KTP)'].get()
            nama = entries['Nama'].get()
            tgl = entries['Tgl Lahir'].get()
            alamat = entries['Alamat'].get()
            jk = combo_jk.get()
            if not id_ktp or not nama or not tgl or not alamat or not jk:
                 messagebox.showwarning("Peringatan", "Semua kolom WAJIB DIISI!")
                 return
            res = self.user.registrasi_pasien(id_ktp, nama, tgl, alamat, jk)
            messagebox.showinfo("Hasil", res)
            if "Sukses" in res: kosongkan_form()
            
        def update_data():
            id_ktp = entries['ID Pasien (KTP)'].get()
            nama = entries['Nama'].get()
            tgl = entries['Tgl Lahir'].get()
            alamat = entries['Alamat'].get()
            jk = combo_jk.get()
            if not id_ktp or not nama or not tgl or not alamat or not jk:
                 messagebox.showwarning("Peringatan", "Semua kolom WAJIB DIISI!")
                 return
            res = self.user.update_pasien(id_ktp, nama, tgl, alamat, jk)
            messagebox.showinfo("Hasil", res)
            if "Sukses" in res: kosongkan_form()
            
        def popup_antrean():
            data_antrean = self.user.lihat_antrean_harian()
            top = tk.Toplevel(self.root)
            top.title("Live Monitor Antrean")
            top.geometry("400x400"); top.configure(bg=WHITE)
            tk.Label(top, text="ANTREAN HARI INI", font=("Segoe UI", 14, "bold"), bg=WHITE, fg=PRIMARY_COLOR).pack(pady=15)
            list_antri = tk.Listbox(top, font=("Consolas", 10), bd=0, bg=BG_MAIN, relief="flat")
            list_antri.pack(fill="both", expand=True, padx=20, pady=10)
            if not data_antrean: list_antri.insert(tk.END, "Belum ada antrean.")
            else:
                for row in data_antrean: list_antri.insert(tk.END, f"No.{row[0]:<3} | {row[1]:<15} | {row[2]}")
        
        ttk.Button(btn_grid, text="🔍 Cari ID", command=cari_data).grid(row=0, column=0, padx=5, pady=5, sticky="ew")
        ttk.Button(btn_grid, text="📝 Daftar Baru", style="Success.TButton", command=simpan_baru).grid(row=0, column=1, padx=5, pady=5, sticky="ew")
        ttk.Button(btn_grid, text="💾 Update Data", command=update_data).grid(row=1, column=0, padx=5, pady=5, sticky="ew")
        ttk.Button(btn_grid, text="🔄 Reset Form", command=kosongkan_form).grid(row=1, column=1, padx=5, pady=5, sticky="ew")
        tk.Frame(right_col, height=20, bg=WHITE).pack() # Spacer
        ttk.Button(right_col, text="📺 Lihat Antrean Hari Ini", style="Primary.TButton", command=popup_antrean).pack(fill="x", pady=10)

    def menu_perawat(self, parent):
        card = ttk.Frame(parent, style="Card.TFrame", padding=30)
        card.pack(fill="both", expand=True)
        ttk.Label(card, text="Pemeriksaan Tanda Vital", style="Header.TLabel").pack(pady=(0, 20))
        frm_top = tk.Frame(card, bg=WHITE)
        frm_top.pack(fill="x", pady=10)
        tk.Label(frm_top, text="Masukkan No. Registrasi:", bg=WHITE, font=("Segoe UI", 10)).pack(side="left")
        ent_reg = ttk.Entry(frm_top, font=("Segoe UI", 12, "bold"), width=20)
        ent_reg.pack(side="left", padx=10)
        frm_grid = tk.Frame(card, bg=WHITE)
        frm_grid.pack(fill="x", pady=20)
        inputs = {}
        fields = ['Berat Badan (kg)', 'Tinggi Badan (cm)', 'Tensi (mmHg)', 'Suhu (C)']
        
        for i, f in enumerate(fields):
            box = tk.Frame(frm_grid, bg="#F4F6F7", padx=15, pady=15, width=200) # Box abu-abu
            box.grid(row=i//2, column=i%2, padx=10, pady=10, sticky="ew")
            tk.Label(box, text=f, bg="#F4F6F7", font=("Segoe UI", 9, "bold"), fg=TEXT_LIGHT).pack(anchor="w")
            ent = ttk.Entry(box, font=("Segoe UI", 14), width=15)
            ent.pack(fill="x", pady=(5,0))
            inputs[f] = ent

        def simpan():
            res = self.user.input_tanda_vital(
                ent_reg.get(), inputs['Berat Badan (kg)'].get(), inputs['Tinggi Badan (cm)'].get(), 
                inputs['Tensi (mmHg)'].get(), inputs['Suhu (C)'].get())
            messagebox.showinfo("Info", res)
            if "Tersimpan" in res:
                ent_reg.delete(0, 'end'); ent_reg.focus()
                for k in inputs: inputs[k].delete(0, 'end')
        ttk.Button(card, text="SIMPAN HASIL PEMERIKSAAN", style="Primary.TButton", command=simpan).pack(fill="x", pady=20, padx=100)

    def menu_dokter(self, parent):
        paned = ttk.PanedWindow(parent, orient="horizontal")
        paned.pack(fill="both", expand=True)
        left_frm = ttk.Frame(paned, style="Card.TFrame", padding=20)
        paned.add(left_frm, weight=1)
        ttk.Label(left_frm, text="Diagnosa & Tindakan", style="Header.TLabel").pack(anchor="w", pady=(0, 15))
        tk.Label(left_frm, text="No. Registrasi", bg=WHITE, fg=TEXT_LIGHT, font=("Segoe UI", 8, "bold")).pack(anchor="w")
        ent_reg = ttk.Entry(left_frm); ent_reg.pack(fill="x", pady=(0, 10))
        tk.Label(left_frm, text="Keluhan Pasien", bg=WHITE, fg=TEXT_LIGHT, font=("Segoe UI", 8, "bold")).pack(anchor="w")
        ent_keluhan = ttk.Entry(left_frm); ent_keluhan.pack(fill="x", pady=(0, 10))
        tk.Label(left_frm, text="Diagnosa Dokter", bg=WHITE, fg=TEXT_LIGHT, font=("Segoe UI", 8, "bold")).pack(anchor="w")
        ent_diag = ttk.Entry(left_frm); ent_diag.pack(fill="x", pady=(0, 10))
        tk.Label(left_frm, text="Tindakan Medis", bg=WHITE, fg=TEXT_LIGHT, font=("Segoe UI", 8, "bold")).pack(anchor="w")
        ent_tindakan = ttk.Entry(left_frm); ent_tindakan.pack(fill="x", pady=(0, 10))
        right_frm = ttk.Frame(paned, style="Card.TFrame", padding=20)
        paned.add(right_frm, weight=1)
        ttk.Label(right_frm, text="E-Resep", style="Header.TLabel").pack(anchor="w", pady=(0, 15))
        frm_add = tk.Frame(right_frm, bg=WHITE)
        frm_add.pack(fill="x", pady=(0, 10)) 
        box_kode = tk.Frame(frm_add, bg=WHITE)
        box_kode.pack(side="left", fill="x", expand=True, padx=(0, 10)) # expand=True agar mengisi sisa ruang
        tk.Label(box_kode, text="KODE OBAT", font=("Segoe UI", 8, "bold"), bg=WHITE, fg=TEXT_LIGHT).pack(anchor="w", pady=(0, 5))
        ent_obat = ttk.Entry(box_kode)
        ent_obat.pack(fill="x")
        box_qty = tk.Frame(frm_add, bg=WHITE)
        box_qty.pack(side="left")    
        tk.Label(box_qty, text="QTY", font=("Segoe UI", 8, "bold"), bg=WHITE, fg=TEXT_LIGHT).pack(anchor="w", pady=(0, 5))
        ent_qty = ttk.Entry(box_qty, width=10)
        ent_qty.pack(fill="x")
    
        self.keranjang_obat = []
        listbox_obat = tk.Listbox(right_frm, height=8, bg="#F8F9F9", bd=0, relief="flat", font=("Segoe UI", 10))
        listbox_obat.pack(fill="both", expand=True, pady=10)
        
        def tambah_obat_ke_list():
            kode, qty_input = ent_obat.get(), ent_qty.get()
            if not kode or not qty_input: return
            if not qty_input.isdigit() or int(qty_input) <= 0:
                messagebox.showerror("Eror", "Qty harus angka positif!"); return
            status, nama, stok = self.user.cek_obat_tersedia(kode)
            if not status: messagebox.showerror("Eror", "Obat tidak ditemukan!"); return
            if int(qty_input) > stok: messagebox.showwarning("Stok", f"Stok {nama} tinggal {stok}"); return
            self.keranjang_obat.append((kode, int(qty_input)))
            listbox_obat.insert(tk.END, f"{nama} ({kode}) - {qty_input} Pcs")
            ent_obat.delete(0, 'end'); ent_qty.delete(0, 'end'); ent_obat.focus()

        def cek_stok_popup():
            self.db.cursor.execute("SELECT kode_obat, nama_obat, stok FROM obat")
            top = tk.Toplevel(self.root); top.geometry("500x400"); top.configure(bg=WHITE)
            tk.Label(top, text="KATALOG OBAT", font=("Segoe UI", 12, "bold"), bg=WHITE, fg=PRIMARY_COLOR).pack(pady=10)
            lb = tk.Listbox(top, font=("Consolas", 10), bd=0, bg="#F4F6F7"); lb.pack(fill="both", expand=True, padx=10, pady=10)
            lb.insert(0, f"{'KODE':<8} {'NAMA OBAT':<25} {'STOK'}")
            lb.insert(1, "-"*50)
            for d in self.db.cursor.fetchall(): lb.insert(tk.END, f"{d[0]:<8} {d[1]:<25} {d[2]}")

        def simpan_final():
            v_reg, v_kel, v_diag, v_tin = ent_reg.get(), ent_keluhan.get(), ent_diag.get(), ent_tindakan.get()
            if not v_reg or not v_kel or not v_diag or not v_tin: messagebox.showwarning("Info", "Data belum lengkap!"); return
            if not self.keranjang_obat: messagebox.showwarning("Info", "Resep obat kosong!"); return
            res = self.user.periksa_multi_obat(v_reg, v_kel, v_diag, v_tin, self.keranjang_obat)
            messagebox.showinfo("Info", res)
            if "Sukses" in res:
                for e in [ent_reg, ent_keluhan, ent_diag, ent_tindakan, ent_obat, ent_qty]: e.delete(0, 'end')
                self.keranjang_obat = []; listbox_obat.delete(0, tk.END)

        btn_box = tk.Frame(right_frm, bg=WHITE)
        btn_box.pack(fill="x")
        ttk.Button(btn_box, text="+ Tambah", command=tambah_obat_ke_list).pack(side="left", padx=5)
        ttk.Button(btn_box, text="Cek Stok", command=cek_stok_popup).pack(side="left", padx=5)
        ttk.Button(parent, text="✔ SELESAI & SIMPAN REKAM MEDIS", style="Success.TButton", command=simpan_final).pack(fill="x", pady=15)

    def menu_kasir(self, parent):
        card = ttk.Frame(parent, style="Card.TFrame", padding=30)
        card.pack(fill="both", expand=True)
        ttk.Label(card, text="Pembayaran Tagihan", style="Header.TLabel").pack(anchor="w")
        search_frm = tk.Frame(card, bg="#E8F8F5", padx=20, pady=20) 
        search_frm.pack(fill="x", pady=20)
        tk.Label(search_frm, text="Masukkan No. Registrasi Pasien:", bg="#E8F8F5", font=("Segoe UI", 10)).pack(anchor="w")
        frm_in = tk.Frame(search_frm, bg="#E8F8F5")
        frm_in.pack(fill="x", pady=5)
        ent_reg = ttk.Entry(frm_in, font=("Segoe UI", 12))
        ent_reg.pack(side="left", fill="x", expand=True)
        self.curr_tagihan, self.total_harus_bayar, self.status_lunas = None, 0, ""
        self.data_transaksi_terakhir = None
        lbl_status = tk.Label(card, text="Menunggu data...", font=("Segoe UI", 12, "italic"), bg=WHITE, fg=TEXT_LIGHT)
        lbl_status.pack(pady=10)
        lbl_total = tk.Label(card, text="Rp 0", font=("Segoe UI", 36, "bold"), bg=WHITE, fg=PRIMARY_COLOR)
        lbl_total.pack(pady=(0, 20))
        frm_pay = tk.Frame(card, bg=WHITE)
        frm_pay.pack(fill="x", padx=50)
        tk.Label(frm_pay, text="Metode Pembayaran", bg=WHITE).pack(anchor="w")
        combo_metode = ttk.Combobox(frm_pay, values=["Tunai", "QRIS", "Transfer Bank", "Kartu Debit"], state="readonly")
        combo_metode.current(0); combo_metode.pack(fill="x", pady=(5,15))
        tk.Label(frm_pay, text="Nominal Bayar (Rp)", bg=WHITE).pack(anchor="w")
        ent_bayar = ttk.Entry(frm_pay, font=("Segoe UI", 12))
        ent_bayar.pack(fill="x", pady=(5,20))

        def cek():
            self.data_transaksi_terakhir = None 
            no_reg_pasien = ent_reg.get()
            data = self.user.cek_tagihan(no_reg_pasien)
            if data:
                self.curr_tagihan, self.total_harus_bayar, self.status_lunas = data[0], float(data[2]), data[3]
                warna, txt_st = (SUCCESS, "LUNAS") if self.status_lunas == 'Lunas' else (DANGER, "BELUM LUNAS")
                lbl_status.config(text=f"Status: {txt_st}", fg=warna, font=("Segoe UI", 12, "bold"))
                lbl_total.config(text=f"Rp {self.total_harus_bayar:,.0f}")
                ent_bayar.config(state='normal'); ent_bayar.delete(0, 'end')
                
                if self.status_lunas == 'Lunas':
                    ent_bayar.insert(0, "LUNAS"); ent_bayar.config(state='disabled')
                    combo_metode.config(state='disabled')
                    try:
                        self.db.cursor.execute("SELECT jumlah, metode, tgl_bayar FROM pembayaran WHERE no_tagihan=?", (self.curr_tagihan,))
                        history = self.db.cursor.fetchone()
                        if history:
                            bayar_dulu = history[0]
                            metode_dulu = history[1]
                            tgl_dulu = history[2] 
                            kembali_dulu = bayar_dulu - self.total_harus_bayar
                            
                            self.data_transaksi_terakhir = {
                                'tagihan': self.curr_tagihan,
                                'no_reg': no_reg_pasien, 
                                'total': self.total_harus_bayar,
                                'bayar': bayar_dulu,
                                'kembali': kembali_dulu,
                                'metode': metode_dulu,
                                'waktu': tgl_dulu 
                            }
                    except: pass
                else:
                    combo_metode.config(state='readonly')
            else:
                lbl_status.config(text="Data Tidak Ditemukan", fg=DANGER)
                lbl_total.config(text="Rp 0")

        def atur_input_uang(event):
            if self.status_lunas == 'Lunas': return 
            if combo_metode.get() == "Tunai":
                ent_bayar.config(state='normal'); ent_bayar.delete(0, 'end'); ent_bayar.focus()
            else:
                ent_bayar.config(state='normal'); ent_bayar.delete(0, 'end')
                if self.total_harus_bayar > 0: ent_bayar.insert(0, f"{self.total_harus_bayar:.0f}")
                ent_bayar.config(state='disabled')
        combo_metode.bind("<<ComboboxSelected>>", atur_input_uang)

        def bayar():
            if not self.curr_tagihan or self.status_lunas == 'Lunas': 
                messagebox.showwarning("Stop", "Cek tagihan dulu / Sudah Lunas!"); return
            metode = combo_metode.get()
            if metode == "Tunai":
                if not ent_bayar.get().isdigit(): messagebox.showerror("Err", "Angka only!"); return
                uang = float(ent_bayar.get())
                if uang < self.total_harus_bayar: messagebox.showerror("Err", "Uang Kurang!"); return
                kembali = uang - self.total_harus_bayar
            else:
                uang, kembali = self.total_harus_bayar, 0
            
            res = self.user.proses_bayar(self.curr_tagihan, uang, metode)
            waktu_skrg = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            self.data_transaksi_terakhir = {
                'tagihan': self.curr_tagihan,
                'no_reg': ent_reg.get(),  
                'total': self.total_harus_bayar,
                'bayar': uang,
                'kembali': kembali,
                'metode': metode,
                'waktu': waktu_skrg 
            }
            messagebox.showinfo("Sukses", f"Pembayaran Berhasil!\nKembali: Rp {kembali:,.0f}")
            cek()

        def cetak_struk_layar():
            if not self.data_transaksi_terakhir: 
                messagebox.showwarning("Warning", "Belum ada data transaksi!\nSilakan Cek Tagihan atau Lakukan Pembayaran."); return
            d = self.data_transaksi_terakhir
            top = tk.Toplevel(self.root)
            top.title("STRUK PEMBAYARAN RESMI")
            top.geometry("400x600")
            top.configure(bg=WHITE)
            kertas = tk.Frame(top, bg=WHITE, padx=20, pady=20)
            kertas.pack(fill="both", expand=True)
            tk.Label(kertas, text="RS BAGOGO JALUKAN", font=("Courier New", 16, "bold"), bg=WHITE, fg=TEXT_DARK).pack()
            tk.Label(kertas, text="Jl. Imogiri No. 99, Yogyakarta", font=("Courier New", 10), bg=WHITE, fg=TEXT_LIGHT).pack()
            tk.Label(kertas, text="Telp: (0123) 98765", font=("Courier New", 10), bg=WHITE, fg=TEXT_LIGHT).pack()
            tk.Label(kertas, text="="*32, font=("Courier New", 12), bg=WHITE, fg=TEXT_LIGHT).pack(pady=5)
            frm_meta = tk.Frame(kertas, bg=WHITE)
            frm_meta.pack(fill="x")
            font_struk = ("Courier New", 10)
            tk.Label(frm_meta, text=f"Waktu : {d.get('waktu', '-')}", font=font_struk, bg=WHITE).pack(anchor="w")
            tk.Label(frm_meta, text=f"Kasir : {self.user.nama}", font=font_struk, bg=WHITE).pack(anchor="w")
            tk.Label(frm_meta, text=f"No.Reg: {d.get('no_reg', '-')}", font=font_struk, bg=WHITE).pack(anchor="w")            
            tk.Label(kertas, text="-"*32, font=("Courier New", 12), bg=WHITE, fg=TEXT_LIGHT).pack(pady=5)
            frm_body = tk.Frame(kertas, bg=WHITE)
            frm_body.pack(fill="x")
            
            def baris_struk(label, nilai, tebal=False):
                f = ("Courier New", 10, "bold") if tebal else ("Courier New", 10)
                row = tk.Frame(frm_body, bg=WHITE)
                row.pack(fill="x", pady=2)
                tk.Label(row, text=label, font=f, bg=WHITE).pack(side="left")
                tk.Label(row, text=nilai, font=f, bg=WHITE).pack(side="right")
            baris_struk("No. Tagihan", d['tagihan'])
            baris_struk("Metode Bayar", d['metode'])
            tk.Label(frm_body, text="."*32, font=("Courier New", 10), bg=WHITE, fg=TEXT_LIGHT).pack(fill="x", pady=5)
            baris_struk("TOTAL TAGIHAN", f"Rp {d['total']:,.0f}", tebal=True)
            baris_struk("DIBAYAR", f"Rp {d['bayar']:,.0f}")
            baris_struk("KEMBALIAN", f"Rp {d['kembali']:,.0f}")
            tk.Label(kertas, text="="*32, font=("Courier New", 12), bg=WHITE, fg=TEXT_LIGHT).pack(pady=10)
            tk.Label(kertas, text="TERIMA KASIH", font=("Courier New", 12, "bold"), bg=WHITE).pack()
            tk.Label(kertas, text="Semoga Lekas Sembuh", font=("Courier New", 10, "italic"), bg=WHITE).pack()
            tk.Button(kertas, text="Tutup", command=top.destroy).pack(pady=20, fill="x")

        ttk.Button(frm_in, text="🔍 CEK TAGIHAN", command=cek).pack(side="right", padx=(5,0))
        btn_area = tk.Frame(card, bg=WHITE)
        btn_area.pack(fill="x", padx=50, pady=20)
        btn_bayar = tk.Button(btn_area, 
                              text="PROSES BAYAR", 
                              bg=SECONDARY_COLOR,  
                              fg=WHITE,            
                              font=("Segoe UI", 10, "bold"), 
                              relief="flat",       
                              cursor="hand2",      
                              command=bayar)
        btn_bayar.pack(side="left", fill="x", expand=True, padx=(0, 5), ipady=10) 
        
        btn_cetak = tk.Button(btn_area, 
                              text="🖨️ CETAK STRUK", 
                              bg="#95a5a6",        
                              fg=WHITE,            
                              font=("Segoe UI", 10, "bold"), 
                              relief="flat", 
                              cursor="hand2",
                              command=cetak_struk_layar)
        btn_cetak.pack(side="right", fill="x", expand=True, padx=(5, 0), ipady=15)

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiRSFull(root)
    root.mainloop()