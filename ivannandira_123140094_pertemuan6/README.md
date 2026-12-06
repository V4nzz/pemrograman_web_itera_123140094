# Tugas Praktikum Pertemuan 6 — RESTful API Mahasiswa & Matakuliah (Pyramid Framework)

> **Praktikum Pemrograman Web — Pertemuan 6 (Pyramid Framework)**  
> Aplikasi backend RESTful API menggunakan **Pyramid Framework**, **SQLAlchemy ORM**, **Alembic Migration**, **Waitress**, dan **PostgreSQL** untuk mengelola data **Mahasiswa** dan **Matakuliah**.

---

## Identitas Praktikan

- **Nama Lengkap** : Ivan Nandira Mangunang
- **NIM** : `123140094`
- **Kelas** : RA (Praktikum Pemrograman Web)
- **Program Studi** : Teknik Informatika, Institut Teknologi Sumatera (ITERA)

---

## Deskripsi Aplikasi

Aplikasi `pyramid_mahasiswa` menyediakan layanan RESTful API berbasis JSON dengan arsitektur modular Pyramid:

- **Model ORM (`models/`):** `Mahasiswa` (`id`, `nim`, `nama`, `jurusan`, `tanggal_lahir`, `alamat`) dan `Matakuliah` (`id`, `kode_mk`, `nama_mk`, `sks`, `semester`), lengkap dengan method `to_dict()`.
- **Migrasi Skema (`alembic/`):** 2 revisi migrasi Alembic terurut (`20261112_01_create_mahasiswa_table.py` dan `20261112_02_create_matakuliah_table.py`).
- **Seeding Awal (`scripts/initialize_db.py`):** Menyisipkan 2 data awal Mahasiswa dan 4 data awal Matakuliah secara idempotent.
- **URL Dispatch (`routes.py`) & Views (`views/`):** Seluruh rute menyertakan predikat `request_method`, validasi input ketat (termasuk `sks > 0` dan `semester > 0` bertipe `int`), serta HTTP status code `200`, `400`, dan `404`.

### Daftar Endpoint API

| Resource | Method | Endpoint | Keterangan |
| :--- | :---: | :--- | :--- |
| Root | `GET` | `/` | Status layanan dan daftar endpoint |
| Mahasiswa | `GET` | `/api/mahasiswa` | Mengambil seluruh data mahasiswa |
| Mahasiswa | `GET` | `/api/mahasiswa/{id}` | Mengambil detail mahasiswa (`404` jika tidak ada) |
| Mahasiswa | `POST` | `/api/mahasiswa` | Menambah mahasiswa (`nim`, `nama`, `jurusan` wajib) |
| Mahasiswa | `PUT` | `/api/mahasiswa/{id}` | Memperbarui data mahasiswa |
| Mahasiswa | `DELETE` | `/api/mahasiswa/{id}` | Menghapus data mahasiswa |
| Matakuliah | `GET` | `/api/matakuliah` | Mengambil seluruh daftar mata kuliah |
| Matakuliah | `GET` | `/api/matakuliah/{id}` | Mengambil detail mata kuliah (`404` jika tidak ada) |
| Matakuliah | `POST` | `/api/matakuliah` | Menambah mata kuliah (`sks` & `semester` integer `> 0`) |
| Matakuliah | `PUT` | `/api/matakuliah/{id}` | Memperbarui data mata kuliah |
| Matakuliah | `DELETE` | `/api/matakuliah/{id}` | Menghapus data mata kuliah |

---

## Panduan Instalasi, Migrasi & Menjalankan Server

### 1. Setup Virtual Environment & Dependensi
```bash
cd ivannandira_123140094_pertemuan6
python -m venv venv

# Aktivasi di Windows PowerShell:
.\venv\Scripts\Activate.ps1

pip install --upgrade pip setuptools
pip install -e ".[testing]"
```

### 2. Setup Database PostgreSQL
Pastikan PostgreSQL berjalan dan buat database serta user sesuai `development.ini`:

```sql
CREATE DATABASE pyramid_mahasiswa;
CREATE USER pyramid_user WITH ENCRYPTED PASSWORD 'pyramid_pass';
GRANT ALL PRIVILEGES ON DATABASE pyramid_mahasiswa TO pyramid_user;
\c pyramid_mahasiswa
GRANT ALL ON SCHEMA public TO pyramid_user;
```

### 3. Migrasi Alembic & Seeding Data Awal
```bash
alembic -c development.ini upgrade head
python -m pyramid_mahasiswa.scripts.initialize_db development.ini
```

### 4. Menjalankan Server & Unit Test
```bash
# Menjalankan server development pada http://localhost:6543
pserve development.ini --reload

# Menjalankan functional tests dengan pytest (2 passed)
pytest -v
```

---

## Bukti Pengujian cURL

### 1. Pengujian CRUD & Validasi Endpoint `/api/mahasiswa`
![Hasil Pengujian cURL Endpoint Mahasiswa](./screenshots/test_mahasiswa.png)

### 2. Pengujian CRUD & Validasi Endpoint `/api/matakuliah`
![Hasil Pengujian cURL Endpoint Matakuliah](./screenshots/test_matakuliah.png)

---

## Struktur Folder Proyek

```text
ivannandira_123140094_pertemuan6/
├── .gitignore
├── README.md
├── development.ini
├── production.ini
├── pytest.ini
├── setup.py
├── screenshots/
│   ├── test_mahasiswa.png
│   └── test_matakuliah.png
└── pyramid_mahasiswa/
    ├── __init__.py
    ├── pshell.py
    ├── routes.py
    ├── alembic/
    │   ├── env.py
    │   ├── script.py.mako
    │   └── versions/
    │       ├── 20261112_01_create_mahasiswa_table.py
    │       └── 20261112_02_create_matakuliah_table.py
    ├── models/
    │   ├── __init__.py
    │   ├── mahasiswa.py
    │   ├── matakuliah.py
    │   └── meta.py
    ├── scripts/
    │   ├── __init__.py
    │   └── initialize_db.py
    ├── tests/
    │   ├── __init__.py
    │   └── test_api.py
    └── views/
        ├── __init__.py
        ├── default.py
        ├── mahasiswa.py
        ├── matakuliah.py
        └── notfound.py
```
