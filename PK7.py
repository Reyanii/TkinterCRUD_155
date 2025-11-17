import tkinter as tk
import tkinter.messagebox as msg
import sqlite3

# --- Membuat Window Utama ---
top = tk.Tk()
top.title("Prediksi Fakultas")
top.geometry("300x300")
top.configure(bg="#f0f0f0")

def simpanData():
    """Mengambil nilai dari entry fields, melakukan prediksi, dan menyimpan data."""
    
    # Mengambil nilai dari entry fields
    try:
        nama = E_nama.get().strip()
        biologi = int(E_bio.get())
        fisika = int(E_fis.get())
        inggris = int(E_ing.get())
    except ValueError:
        msg.showerror("Input Error", "Nilai harus angka dan Nama tidak boleh kosong.")
        return

    # 1. Logika Prediksi Fakultas
    nilai_tertinggi = max(biologi, fisika, inggris)
    
    if nilai_tertinggi == biologi:
        prediksi = "Kedokteran"
    elif nilai_tertinggi == fisika:
        prediksi = "Teknik"
    elif nilai_tertinggi == inggris:
        prediksi = "Bahasa"
    else:
        prediksi = "Tidak Terdefinisi"
        
    # 2. Koneksi dan Operasi Database
    con = sqlite3.connect("prediksi_siswa.db")
    cur = con.cursor()
    
    # Membuat tabel nilai_siswa jika belum ada
    cur.execute("""
        CREATE TABLE IF NOT EXISTS nilai_siswa (
            nama_siswa TEXT, 
            biologi INTEGER, 
            fisika INTEGER, 
            inggris INTEGER, 
            prediksi_fakultas TEXT
        )
    """)
    
    # Memasukkan data baru ke tabel
    cur.execute(
        "INSERT INTO nilai_siswa VALUES (?, ?, ?, ?, ?)", 
        (nama, biologi, fisika, inggris, prediksi)
    )
    
    # Commit perubahan dan menutup koneksi
    con.commit()
    con.close()
    
    # Menampilkan pesan sukses
    msg.showinfo(
        "Sukses", 
        f"Data berhasil disimpan!\nPrediksi Fakultas: {prediksi}"
    )


# --- Membuat Label dan Entry Fields ---

# Nama Siswa
tk.Label(top, text="Nama Siswa:", bg="#f0f0f0").pack(pady=(10, 0))
E_nama = tk.Entry(top, bd=2)
E_nama.pack()

# Biologi
tk.Label(top, text="Nilai Biologi:", bg="#f0f0f0").pack(pady=(5, 0))
E_bio = tk.Entry(top, bd=2)
E_bio.pack()

# Fisika
tk.Label(top, text="Nilai Fisika:", bg="#f0f0f0").pack(pady=(5, 0))
E_fis = tk.Entry(top, bd=2)
E_fis.pack()

# Inggris
tk.Label(top, text="Nilai Inggris:", bg="#f0f0f0").pack(pady=(5, 0))
E_ing = tk.Entry(top, bd=2)
E_ing.pack()

# --- Membuat Tombol ---
tombolSimpan = tk.Button(
    top, 
    text="Submit Nilai & Prediksi", 
    command=simpanData,
    bg="#4CAF50", fg="white"
)
tombolSimpan.pack(pady=15)

# Menjalankan main loop
top.mainloop()