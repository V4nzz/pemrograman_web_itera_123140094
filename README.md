# Praktikum Pemrograman Web - Institut Teknologi Sumatera (ITERA)

Repositori ini berisi kumpulan tugas dan proyek praktikum mata kuliah **Pemrograman Web** Program Studi Teknik Informatika, Institut Teknologi Sumatera.

---

## 👨‍💻 Identitas Mahasiswa

- **Nama** : Ivan Nandira Mangunang
- **NIM** : 123140094
- **Program Studi** : Teknik Informatika
- **Institusi** : Institut Teknologi Sumatera (ITERA)

---

## 📁 Daftar Tugas & Proyek Praktikum

| No | Direktori / Modul | Topik / Judul Proyek | Deskripsi Singkat | Tech Stack |
| :---: | :--- | :--- | :--- | :--- |
| **01** | [`ivannandira_123140094_pertemuan1`](./ivannandira_123140094_pertemuan1/) | **Mini POS (Point of Sale)** | Aplikasi kasir & keranjang belanja interaktif dengan kalkulasi subtotal, diskon kupon, pajak, dan cetak struk. | HTML5, CSS3, Vanilla JS |
| **02** | [`ivannandira_123140094_pertemuan2`](./ivannandira_123140094_pertemuan2/) | **StudentFlow (Dashboard Mahasiswa)** | Dashboard manajemen akademik mahasiswa (jadwal kuliah, to-do list tugas, tracker IPK, kalkulator nilai, dan pomodoro). | HTML5, CSS3 Modern, Vanilla JS, LocalStorage |
| **03** | [`ivannandira_123140094_pertemuan3`](./ivannandira_123140094_pertemuan3/) | **PustakaKu (Manajemen Buku Pribadi)** | Aplikasi manajemen koleksi buku pribadi berbasis React dengan CRUD, filter status, pencarian, halaman statistik, persistensi localStorage, dan unit testing. | React 18, Vite, React Router, PropTypes, Vitest, RTL |
| **04** | [`ivannandira_123140094_pertemuan4`](./ivannandira_123140094_pertemuan4/) | **Python Dasar (BMI, Nilai Mahasiswa, Modul Matematika)** | Implementasi dasar pemrograman Python: kalkulator BMI interaktif, pengelolaan nilai mahasiswa berbasis list/dictionary, serta modul matematika & konversi suhu sesuai PEP 8. | Python 3, Modular Programming, PEP 8 |
| **05** | [`ivannandira_123140094_pertemuan5`](./ivannandira_123140094_pertemuan5/) | **Sistem Manajemen Perpustakaan (Python OOP)** | Implementasi sistem perpustakaan berbasis OOP Python dengan Abstract Base Class, Inheritance, Encapsulation (`@property` & private attributes), dan Polymorphism. | Python 3, OOP (ABC, Inheritance, Encapsulation, Polymorphism) |
| **06** | [`ivannandira_123140094_pertemuan6`](./ivannandira_123140094_pertemuan6/) | **RESTful API Mahasiswa & Matakuliah (Pyramid Framework)** | Aplikasi backend RESTful API menggunakan Pyramid Framework, SQLAlchemy ORM, Alembic Migration, Waitress, dan PostgreSQL dengan pengujian WebTest & cURL. | Python 3, Pyramid, SQLAlchemy, Alembic, PostgreSQL, Waitress, Pytest |
| **07** | [`ivannandira_123140094_pertemuan7`](./ivannandira_123140094_pertemuan7/) | **BrewBase API (Category & MenuItem — SQLAlchemy, Alembic & Pyramid)** | RESTful API berlapis (Models berelasi, Marshmallow Schemas, Service Layer, CORS, Alembic Migrations, `.env`, dan 8 pengujian Pytest + WebTest). | Python 3, Pyramid, SQLAlchemy, Alembic, Marshmallow, PostgreSQL, Pytest |

> *(Daftar di atas akan terus diperbarui seiring berjalannya praktikum setiap pertemuan)*

---

## 🚀 Cara Menjalankan Proyek Secara Lokal

1. **Clone repositori ini:**
   ```bash
   git clone https://github.com/V4nzz/pemrograman_web_itera_123140094.git
   ```

2. **Masuk ke direktori repositori:**
   ```bash
   cd pemrograman_web_itera_123140094
   ```

3. **Buka folder tugas yang diinginkan:**
   - Untuk **Pertemuan 1**: Buka file `ivannandira_123140094_pertemuan1/index.html` di browser Anda atau gunakan ekstensi *Live Server* di VS Code.
   - Untuk **Pertemuan 2**: Buka file `ivannandira_123140094_pertemuan2/index.html` di browser Anda.
   - Untuk **Pertemuan 3**: Masuk ke direktori `ivannandira_123140094_pertemuan3`, jalankan `npm install`, lalu jalankan `npm run dev` (atau `npm test` untuk menjalankan unit test).
   - Untuk **Pertemuan 4**: Masuk ke direktori `ivannandira_123140094_pertemuan4`, lalu jalankan masing-masing skrip (`python tugas1_bmi.py`, `python tugas2_nilai_mahasiswa.py`, atau `python main.py`).
   - Untuk **Pertemuan 5**: Masuk ke direktori `ivannandira_123140094_pertemuan5/tugas_perpustakaan`, lalu jalankan `python main.py`.
   - Untuk **Pertemuan 6**: Masuk ke direktori `ivannandira_123140094_pertemuan6`, aktifkan virtual environment, jalankan migrasi `alembic -c development.ini upgrade head`, seeding `python -m pyramid_mahasiswa.scripts.initialize_db development.ini`, dan jalankan `pserve development.ini --reload`.
   - Untuk **Pertemuan 7**: Masuk ke direktori `ivannandira_123140094_pertemuan7`, salin `.env.example` menjadi `.env`, aktifkan virtual environment, jalankan `alembic -c development.ini upgrade head`, seeding `python -m cafe_api.scripts.initialize_db development.ini`, lalu jalankan `pserve development.ini --reload` atau `pytest -v`.

---

## 🛠️ Ringkasan Teknologi yang Digunakan

- **Markup & Struktur:** HTML5 Semantic Elements
- **Styling & Layout:** Vanilla CSS3 (CSS Grid, Flexbox, CSS Variables, Glassmorphism & Responsive Design)
- **Logika & Interaktivitas:** JavaScript (ES6+), DOM Manipulation, LocalStorage API
- **Frontend Framework & Tooling:** React 18 (Hooks, Context API, Custom Hooks, PropTypes), React Router, Vite
- **Backend / Scripting Dasar:** Python 3 (Fungsi, Struktur Data, Modularisasi, PEP 8, Object-Oriented Programming)
- **Backend Framework & Database:** Pyramid Framework, SQLAlchemy ORM, Alembic Migration, Marshmallow, python-dotenv, PostgreSQL, Waitress
- **Testing:** Vitest, React Testing Library, Pytest, WebTest
- **Version Control:** Git & GitHub

---

## 📄 Lisensi & Catatan Akademik
Karya di repositori ini ditujukan untuk kebutuhan akademik dan pembelajaran mata kuliah Pemrograman Web ITERA.
