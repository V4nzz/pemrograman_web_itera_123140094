# Tugas Praktikum Pertemuan 5 — Sistem Manajemen Perpustakaan (Python OOP)

> **Praktikum Pemrograman Web — Pertemuan 5 (Python OOP)**  
> Implementasi sistem manajemen perpustakaan sederhana berbasis **Object-Oriented Programming (OOP)** Python dengan penerapan Abstract Base Class, Inheritance, Encapsulation (`@property` & private attributes), dan Polymorphism.

---

## Identitas Mahasiswa

- **Nama Lengkap** : Ivan Nandira Mangunang
- **NIM** : `123140094`
- **Kelas** : RA (Praktikum Pemrograman Web)
- **Program Studi** : Teknik Informatika, Institut Teknologi Sumatera (ITERA)

---

## Deskripsi Program & Penerapan 4 Pilar OOP

Sistem Manajemen Perpustakaan (**`tugas_perpustakaan/`**) mengelola koleksi buku dan majalah, pendaftaran anggota, peminjaman dan pengembalian item, pencarian berdasarkan ID maupun judul, serta simulasi perhitungan denda keterlambatan secara polimorfik.

| Pilar OOP | Implementasi di Proyek | Lokasi Berkas |
| :--- | :--- | :--- |
| **Abstraction (ABC)** | `LibraryItem(ABC)` mendefinisikan kontrak abstract property `kategori` dan abstract method `get_detail()` serta `hitung_denda(hari_terlambat)` menggunakan `@abstractmethod` sehingga tidak dapat diinstansiasi langsung. | `tugas_perpustakaan/library_item.py` |
| **Inheritance** | Subclass `Book` dan `Magazine` mewarisi `LibraryItem` melalui `super().__init__()` dan menambahkan atribut spesifik (`author`, `pages`, `isbn` untuk buku; `issue_number`, `publisher` untuk majalah). | `tugas_perpustakaan/library_item.py` |
| **Encapsulation & `@property`** | Penggunaan atribut protected (`_item_id`, `_title`, `_year`, `_member_id`) dan private (`__is_borrowed`, `__borrowed_items`, `__koleksi`, `__anggota`) yang dilindungi validasi `@property` getter/setter serta mengembalikan salinan daftar (`list(...)`) agar tidak dimutasi dari luar. | `library_item.py`, `member.py`, `library.py` |
| **Polymorphism** | Method `tampilkan_katalog()` dan `simulasi_denda()` di `Library` memanggil `item.kategori`, `item.get_detail()`, dan `item.hitung_denda()` secara seragam terhadap koleksi heterogen `Book` (denda Rp 2.000/hari) dan `Magazine` (denda Rp 1.000/hari), dilengkapi dunder `__str__` dan `__repr__`. | `tugas_perpustakaan/library.py`, `library_item.py` |

---

## Panduan Menjalankan Program

Pastikan **Python 3.10+** (atau Python 3.8+) telah terpasang di sistem.

```bash
# 1. Masuk ke folder tugas perpustakaan dan jalankan program utama
cd ivannandira_123140094_pertemuan5/tugas_perpustakaan
python main.py
```

Untuk menjalankan skrip latihan modul di folder `latihan/`:

```bash
cd ivannandira_123140094_pertemuan5/latihan
python 06_abstract_class.py
```

---

## Screenshot Output Terminal

Bukti eksekusi `python main.py` yang mendemonstrasikan penambahan item (`Book` dan `Magazine`), penampilan katalog lengkap & item tersedia, pencarian berdasarkan ID dan judul, peminjaman/pengembalian oleh `Member`, simulasi denda polimorfik, serta validasi `ABC` & enkapsulasi:

![Output Terminal Sistem Manajemen Perpustakaan OOP](./screenshots/output_perpustakaan.png)

---

## Struktur Berkas Proyek

```text
ivannandira_123140094_pertemuan5/
├── .gitignore
├── README.md
├── latihan/
│   ├── 01_everything_is_object.py
│   ├── 01_procedural_vs_oop.py
│   ├── 02_class_object.py
│   ├── 03_inheritance.py
│   ├── 04_encapsulation.py
│   ├── 05_polymorphism.py
│   └── 06_abstract_class.py
├── screenshots/
│   └── output_perpustakaan.png
└── tugas_perpustakaan/
    ├── library.py
    ├── library_item.py
    ├── main.py
    └── member.py
```
