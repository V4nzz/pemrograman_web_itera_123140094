# BrewBase API (`cafe_api`) — Pertemuan 7 (SQLAlchemy, Alembic & Pyramid)

> **Praktikum Pemrograman Web — Pertemuan 7**  
> RESTful API berlapis (*Models, Schemas, Services, Views, Alembic Migrations*) untuk mengelola data **Category** dan **MenuItem** yang saling berelasi menggunakan **Pyramid**, **SQLAlchemy 2.0**, **Alembic**, **Marshmallow 3**, dan **PostgreSQL**.

---

## Identitas Praktikan

- **Nama Lengkap** : Ivan Nandira Mangunang
- **NIM** : `123140094`
- **Kelas** : RA (Praktikum Pemrograman Web)
- **Program Studi** : Teknik Informatika, Institut Teknologi Sumatera (ITERA)

---

## Deskripsi Relasi 2 Model (One-to-Many)

Aplikasi ini memodelkan katalog kafe dengan dua entitas yang saling terhubung melalui **Foreign Key** dan **`relationship()`** SQLAlchemy:

1. **`Category` (`categories`)** — merepresentasikan kelompok menu (`id`, `name`, `slug`, `description`, `is_active`, `created_at`, `updated_at`).
   - Memiliki relasi `items = relationship('MenuItem', back_populates='category', lazy='selectin')`.
2. **`MenuItem` (`menu_items`)** — merepresentasikan item menu (`id`, `name`, `sku`, `description`, `price`, `stock`, `category_id`, `is_active`, `created_at`, `updated_at`).
   - Memiliki kolom Foreign Key `category_id = Column(Integer, ForeignKey('categories.id', ondelete='RESTRICT'), nullable=False)` dan relasi `category = relationship('Category', back_populates='items', lazy='joined')`.

Aturan bisnis pada **Service Layer (`cafe_api/services/`)**:
- Setiap `MenuItem` wajib merujuk ke `Category` yang ada dan berstatus aktif (`is_active == True`).
- Kategori yang masih memiliki `MenuItem` aktif tidak dapat dihapus (`400 Bad Request`) untuk menjaga integritas referensial.
- Penghapusan (`DELETE`) menerapkan **soft delete** (`is_active = False`), dan `PUT /api/v1/menu-items/{id}` menyegarkan relasi `category` secara otomatis saat `category_id` diubah.

### Daftar Endpoint API

| Resource | Method | Endpoint | Status Code | Keterangan |
| :--- | :---: | :--- | :---: | :--- |
| Root | `GET` | `/` | `200` | Status layanan dan daftar endpoint |
| Category | `GET` | `/api/v1/categories` | `200` | Daftar kategori aktif beserta nested `items` |
| Category | `POST` | `/api/v1/categories` | `201` / `400` | Tambah kategori (validasi Marshmallow + cek duplikat) |
| Category | `GET` | `/api/v1/categories/{id}` | `200` / `404` | Detail kategori beserta daftar item aktif |
| Category | `PUT` | `/api/v1/categories/{id}` | `200` / `400` / `404` | Pembaruan parsial kategori |
| Category | `DELETE` | `/api/v1/categories/{id}` | `204` / `400` / `404` | Soft delete kategori (ditolak jika masih ada item aktif) |
| MenuItem | `GET` | `/api/v1/menu-items` | `200` | Daftar menu aktif (mendukung `?category_id=`) |
| MenuItem | `POST` | `/api/v1/menu-items` | `201` / `400` | Tambah menu (validasi `price > 0`, `stock >= 0`, SKU unik) |
| MenuItem | `GET` | `/api/v1/menu-items/{id}` | `200` / `404` | Detail menu beserta nested `category` |
| MenuItem | `PUT` | `/api/v1/menu-items/{id}` | `200` / `400` / `404` | Pembaruan parsial menu & pemindahan kategori |
| MenuItem | `DELETE` | `/api/v1/menu-items/{id}` | `204` / `404` | Soft delete menu item |

---

## Langkah Instalasi & Konfigurasi `.env`

```bash
# 1. Masuk ke folder project
cd ivannandira_123140094_pertemuan7

# 2. Buat dan aktifkan virtual environment
python -m venv venv
# Windows PowerShell:
.\venv\Scripts\Activate.ps1

# 3. Install package & dependensi testing
pip install --upgrade pip setuptools
pip install -e ".[testing]"

# 4. Salin template .env dan sesuaikan kredensial PostgreSQL Anda
copy .env.example .env
```

Isi file `.env`:
```env
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
DB_NAME=cafe_api_db
APP_SECRET=ganti_dengan_secret_key_acak
DEBUG=true
```

Buat database di PostgreSQL:
```sql
CREATE DATABASE cafe_api_db;
```

---

## Perintah Migrasi Alembic & Seeding Awal

```bash
# Menerapkan migrasi skema tabel categories & menu_items
alembic -c development.ini upgrade head

# Memeriksa revisi migrasi aktif
alembic -c development.ini current

# Mengisi data awal Category (3) dan MenuItem (5) secara idempotent
python -m cafe_api.scripts.initialize_db development.ini
```

---

## Menjalankan Server `pserve`

```bash
pserve development.ini --reload
```
Server API berjalan pada `http://localhost:6543` dengan dukungan header **CORS** dan handler preflight `OPTIONS`.

---

## Pengujian (`pytest` & `curl`)

Jalankan unit & functional tests (`8 passed`, menggunakan database SQLite in-memory terisolasi melalui `tests/conftest.py` dan `testing.ini`):

```bash
pytest -v
```

### Bukti Eksekusi `pytest -v`
![Hasil Eksekusi Pytest](./screenshots/test_pytest.png)

### Bukti Pengujian Live `curl` Endpoints
![Hasil Pengujian Live cURL](./screenshots/test_api_curl.png)

---

## Struktur Folder Proyek

```text
ivannandira_123140094_pertemuan7/
├── .env.example
├── .gitignore
├── README.md
├── development.ini
├── production.ini
├── pytest.ini
├── requirements.txt
├── setup.py
├── testing.ini
├── screenshots/
│   ├── test_api_curl.png
│   └── test_pytest.png
├── tests/
│   ├── conftest.py
│   └── test_api.py
└── cafe_api/
    ├── __init__.py
    ├── routes.py
    ├── alembic/
    │   ├── env.py
    │   ├── script.py.mako
    │   └── versions/
    │       └── 20261206_01_create_categories_and_menu_items.py
    ├── models/
    │   ├── __init__.py
    │   ├── base.py
    │   ├── category.py
    │   ├── menu_item.py
    │   └── meta.py
    ├── schemas/
    │   ├── __init__.py
    │   ├── category.py
    │   └── menu_item.py
    ├── scripts/
    │   ├── __init__.py
    │   └── initialize_db.py
    ├── services/
    │   ├── __init__.py
    │   ├── category.py
    │   └── menu_item.py
    └── views/
        ├── __init__.py
        ├── category.py
        ├── cors.py
        ├── default.py
        ├── menu_item.py
        └── notfound.py
```
