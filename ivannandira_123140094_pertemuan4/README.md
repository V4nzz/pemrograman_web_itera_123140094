# Tugas Praktikum Pertemuan 4 — Dasar Pemrograman Python

> **Praktikum Pemrograman Web — Pertemuan 4 (Python Dasar)**  
> Implementasi fundamental bahasa Python (variabel, operator, struktur kendali, fungsi, struktur data list & dictionary, serta modularisasi kode sesuai standar PEP 8).

---

## Identitas Mahasiswa

- **Nama Lengkap** : Ivan Nandira Mangunang
- **NIM** : `123140094`
- **Kelas** : RA (Praktikum Pemrograman Web)
- **Program Studi** : Teknik Informatika, Institut Teknologi Sumatera (ITERA)

---

## Deskripsi Alur Kerja & Fungsi Program

### 1. Soal 1: Program Penghitung BMI Sederhana (`tugas1_bmi.py`)
Program kalkulator **Body Mass Index (BMI)** interaktif yang menerima input berat badan (kg) dan tinggi badan (m), menghitung nilai BMI, lalu mengklasifikasikan hasilnya ke dalam 4 kategori (`Berat badan kurang`, `Berat badan normal`, `Berat badan berlebih`, `Obesitas`) dengan format 2 angka desimal.

- `hitung_bmi(berat_kg, tinggi_m)` — menghitung `berat_kg / (tinggi_m * tinggi_m)` dengan validasi nilai positif.
- `tentukan_kategori_bmi(bmi)` — menentukan kategori status berat badan menggunakan percabangan `if-elif-else`.
- `minta_input_positif(prompt)` — membaca dan memvalidasi input numerik positif dari pengguna melalui terminal.
- `main()` — mengorkestrasi alur input, perhitungan, dan pencetakan hasil ke terminal.

### 2. Soal 2: Pengelolaan Data Nilai Mahasiswa (`tugas2_nilai_mahasiswa.py`)
Program pengolahan data nilai mahasiswa menggunakan **list of dictionaries** (6 mahasiswa dengan kunci `nama`, `nim`, `nilai_uts`, `nilai_uas`, `nilai_tugas`), menghitung nilai akhir berbobot (`30% UTS + 40% UAS + 30% Tugas`), menentukan grade huruf `A`–`E`, mencetak tabel rapi ke terminal, serta mencari mahasiswa dengan nilai akhir tertinggi dan terendah.

- `hitung_nilai_akhir(nilai_uts, nilai_uas, nilai_tugas)` — menghitung skor akhir berbobot.
- `tentukan_grade(nilai_akhir)` — mengonversi nilai akhir menjadi grade `A`, `B`, `C`, `D`, atau `E`.
- `proses_data_mahasiswa(daftar_mahasiswa)` — menyusun list baru berisi data lengkap mahasiswa beserta `nilai_akhir` dan `grade`.
- `cari_nilai_ekstrem(daftar_hasil)` — mencari mahasiswa dengan nilai akhir tertinggi dan terendah.
- `tampilkan_tabel(daftar_hasil)` — menampilkan rekapitulasi nilai dalam format tabel ASCII terstruktur.
- `main()` — menjalankan pemrosesan data, mencetak tabel, rata-rata kelas, serta nilai tertinggi dan terendah.

### 3. Soal 3: Modul Matematika & Program Utama (`math_operations.py` & `main.py`)
Pemisahan logika perhitungan geometri dan konversi suhu ke dalam modul `math_operations.py`, kemudian diuji pada program utama `main.py` menggunakan **3 cara import berbeda** (`import math_operations`, `import math_operations as mo`, dan `from math_operations import ...`).

- **Konstanta di `math_operations.py`:** `PI = 3.14159`
- **Fungsi Geometri:** `luas_persegi`, `keliling_persegi`, `luas_persegi_panjang`, `keliling_persegi_panjang`, `luas_lingkaran`, `keliling_lingkaran`
- **Fungsi Konversi Suhu:** `celsius_ke_fahrenheit`, `celsius_ke_kelvin`
- **Program Utama (`main.py`):** `tampilkan_kalkulasi_geometri()`, `tampilkan_konversi_suhu()`, dan `main()`

---

## Cara Menjalankan Program

Pastikan **Python 3.10+** (atau Python 3.8+) telah terpasang. Buka terminal pada folder `ivannandira_123140094_pertemuan4`:

```bash
# 1. Menjalankan Soal 1: Penghitung BMI Interaktif
python tugas1_bmi.py

# 2. Menjalankan Soal 2: Pengelolaan Data Nilai Mahasiswa
python tugas2_nilai_mahasiswa.py

# 3. Menjalankan Soal 3: Program Pengujian Modul Matematika
python main.py
```

---

## Bukti Eksekusi Program (Screenshot Terminal)

### Soal 1 — `tugas1_bmi.py`
![Output Terminal Soal 1 - Penghitung BMI](./screenshots/tugas1_bmi.png)

### Soal 2 — `tugas2_nilai_mahasiswa.py`
![Output Terminal Soal 2 - Nilai Mahasiswa](./screenshots/tugas2_nilai_mahasiswa.png)

### Soal 3 — `main.py` (`math_operations.py`)
![Output Terminal Soal 3 - Modul Matematika](./screenshots/tugas3_math_operations.png)

---

## Standar Kode & Struktur Proyek

- Seluruh fungsi dilengkapi **docstring** (deskripsi parameter dan nilai kembalian) serta **type hints**.
- Penulisan kode mengikuti konvensi **PEP 8** (indentasi 4 spasi dan penamaan `snake_case`).
- Direktori `__pycache__/` dan `venv/` dikecualikan melalui `.gitignore`.

```text
ivannandira_123140094_pertemuan4/
├── .gitignore
├── README.md
├── main.py
├── math_operations.py
├── tugas1_bmi.py
├── tugas2_nilai_mahasiswa.py
└── screenshots/
    ├── tugas1_bmi.png
    ├── tugas2_nilai_mahasiswa.png
    └── tugas3_math_operations.png
```
