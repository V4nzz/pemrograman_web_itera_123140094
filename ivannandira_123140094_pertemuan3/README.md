# PustakaKu — Aplikasi Manajemen Buku Pribadi

> **Praktikum Pemrograman Web — Pertemuan 3 (React Basics)**  
> Aplikasi web berbasis **React 18 + Vite** untuk mencatat koleksi buku yang dimiliki, sedang dibaca, atau ingin dibeli.

---

## Identitas Praktikan

- **Nama Lengkap** : Ivan Nandira Mangunang
- **NIM** : `123140094`
- **Kelas** : RA (Praktikum Pemrograman Web)
- **Program Studi** : Teknik Informatika, Institut Teknologi Sumatera (ITERA)

---

## Deskripsi Aplikasi

**PustakaKu** adalah aplikasi manajemen buku pribadi berbasis React yang memungkinkan pengguna mencatat dan mengelola daftar buku dalam tiga status koleksi:

- **Dimiliki (`milik`)** — buku yang sudah menjadi koleksi pribadi.
- **Sedang Dibaca (`baca`)** — buku yang sedang aktif dibaca saat ini.
- **Ingin Dibeli (`beli`)** — daftar buku incaran (*wishlist*).

### Fitur Utama

1. **Tambah Buku Baru & Validasi Form**: Input judul buku, nama penulis, dan status koleksi dengan validasi kolom wajib isi (minimal 2 karakter) serta umpan balik error visual secara langsung.
2. **Edit & Hapus Buku**: Pembaruan data buku langsung melalui formulir dalam mode edit (lengkap dengan tombol *Batal*) dan penghapusan item secara *immutable*.
3. **Filter Status & Pencarian Cepat**: Penyaringan daftar buku berdasarkan status (`Semua`, `Dimiliki`, `Sedang Dibaca`, `Ingin Dibeli`) serta pencarian *real-time* berdasarkan judul maupun nama penulis.
4. **Persistensi Data Otomatis (`localStorage`)**: Seluruh perubahan daftar buku tersimpan otomatis di `window.localStorage` melalui custom hook `useLocalStorage`.
5. **Halaman Statistik Koleksi (`/stats`)**: Menampilkan ringkasan total buku, jumlah dan persentase tiap status, progress bar distribusi, serta daftar buku yang sedang dibaca melalui custom hook `useBookStats`.

---

## Panduan Instalasi & Menjalankan Aplikasi

Pastikan **Node.js** (v18+ / v20+) dan **npm** sudah terpasang di sistem.

```bash
# 1. Masuk ke folder project
cd ivannandira_123140094_pertemuan3

# 2. Pasang seluruh dependensi
npm install

# 3. Jalankan server pengembangan (development)
npm run dev
```

Perintah lain yang tersedia:

```bash
# Menjalankan unit test dengan Vitest & React Testing Library
npm test

# Membuat production build di folder dist/
npm run build
```

---

## Tangkapan Layar Antarmuka (Screenshot)

### 1. Halaman Utama — Koleksi Buku (`/`)
Menampilkan formulir tambah/edit buku di sisi kiri, serta filter status, kolom pencarian, dan daftar kartu buku di sisi kanan.

![Halaman Utama PustakaKu](./screenshots/home.png)

### 2. Halaman Statistik Koleksi (`/stats`)
Menampilkan kartu ringkasan jumlah buku per status, visualisasi distribusi persentase, dan daftar buku yang berstatus *Sedang Dibaca*.

![Halaman Statistik PustakaKu](./screenshots/stats.png)

---

## Penjelasan Fitur React yang Digunakan

| Konsep / Fitur | Implementasi di Proyek | Lokasi File |
| :--- | :--- | :--- |
| **Functional Components & Hooks (`useState`, `useEffect`)** | Seluruh UI dibangun sebagai functional component. `useState` mengelola input form, filter, pencarian, mode edit, dan pesan feedback; `useEffect` menyinkronkan form saat mode edit berubah, memperbarui `document.title`, membersihkan timeout feedback, dan menyimpan data ke `localStorage`. | `src/components/`, `src/pages/`, `src/hooks/useLocalStorage.js` |
| **Komponen Reusable + `PropTypes`** | Komponen `Navbar`, `BookForm`, `BookFilter`, `BookList`, `BookItem`, serta halaman `Home`, `Stats`, `NotFound`, dan `App`/`AppLayout` seluruhnya terpisah secara modular dan dilengkapi validasi `PropTypes` (termasuk `bookPropType` bersama). | `src/components/*`, `src/pages/*`, `src/context/BookContext.jsx` |
| **Custom Hooks (2 Hook)** | 1. `useLocalStorage(key, initialValue)` untuk membaca/menulis data ke `localStorage` dengan lazy initializer dan `try/catch`.<br>2. `useBookStats(books)` menggunakan `useMemo` untuk menghitung total, jumlah, persentase tiap status, dan daftar buku *Sedang Dibaca*. | `src/hooks/useLocalStorage.js`, `src/hooks/useBookStats.js` |
| **Global State (Context API)** | `BookContext` dan `BookProvider` menyediakan state `books` beserta fungsi `addBook`, `updateBook`, dan `deleteBook` yang bersifat *immutable* (`spread`, `.map()`, `.filter()`), diakses melalui custom consumer hook `useBooks()`. | `src/context/BookContext.jsx` |
| **Multi-Page Routing (`react-router-dom`)** | Menggunakan `BrowserRouter`, `Routes`, `Route`, `NavLink`, dan `Link` untuk navigasi antar halaman `/` (Koleksi), `/stats` (Statistik), serta fallback route `*` (`NotFound`). | `src/App.jsx`, `src/components/Navbar/Navbar.jsx` |
| **Error Handling & Validasi Form** | Validasi input kosong/terlalu pendek pada `BookForm` menampilkan border merah, atribut `aria-invalid`, dan pesan error `role="alert"` yang otomatis hilang ketika pengguna memperbaiki input. | `src/components/BookForm/BookForm.jsx` |

---

## Laporan Testing (Vitest & React Testing Library)

Seluruh unit test dan integration test dijalankan menggunakan **Vitest** (`v2.1.9`) dan **React Testing Library** (`jsdom`), dengan total **3 file test** dan **8 skenario test** yang seluruhnya **PASS**.

![Hasil Eksekusi Unit Test di Terminal](./screenshots/test-result.png)

### Ringkasan Skenario Unit Test

| File Test | Skenario yang Diuji | Status |
| :--- | :--- | :---: |
| `src/components/BookForm/BookForm.test.jsx` | Menampilkan pesan error validasi visual (`role="alert"`) saat submit dengan input kosong dan mencegah `onSubmit` terpanggil | ✅ Pass |
| `src/components/BookForm/BookForm.test.jsx` | Memanggil `onSubmit` dengan payload yang sudah di-`trim()` saat input valid lalu mereset form | ✅ Pass |
| `src/components/BookForm/BookForm.test.jsx` | Mengisi input dari `editingBook` pada mode edit dan memanggil `onCancelEdit` saat tombol *Batal* diklik | ✅ Pass |
| `src/components/BookList/BookList.test.jsx` | Menampilkan *empty state* yang sesuai saat koleksi kosong maupun saat tidak ada hasil filter yang cocok | ✅ Pass |
| `src/components/BookList/BookList.test.jsx` | Merender daftar buku beserta badge status dan memanggil callback `onEdit` & `onDelete` dengan argumen tepat | ✅ Pass |
| `src/App.test.jsx` | Menambah buku baru melalui formulir di halaman `Home` dan memverifikasi data tersimpan di `localStorage` | ✅ Pass |
| `src/App.test.jsx` | Memfilter buku berdasarkan status dan mencari buku berdasarkan judul atau nama penulis | ✅ Pass |
| `src/App.test.jsx` | Navigasi ke rute `/stats` dan memastikan ringkasan statistik dari `useBookStats` tampil akurat | ✅ Pass |

---

## Struktur Folder Proyek

```text
ivannandira_123140094_pertemuan3/
├── .gitignore
├── index.html
├── package.json
├── vite.config.js
├── README.md
├── screenshots/
│   ├── home.png
│   ├── stats.png
│   └── test-result.png
└── src/
    ├── components/
    │   ├── BookFilter/
    │   │   ├── BookFilter.css
    │   │   └── BookFilter.jsx
    │   ├── BookForm/
    │   │   ├── BookForm.css
    │   │   ├── BookForm.jsx
    │   │   └── BookForm.test.jsx
    │   ├── BookList/
    │   │   ├── BookItem.jsx
    │   │   ├── BookList.css
    │   │   ├── BookList.jsx
    │   │   └── BookList.test.jsx
    │   └── Navbar/
    │       ├── Navbar.css
    │       └── Navbar.jsx
    ├── context/
    │   └── BookContext.jsx
    ├── hooks/
    │   ├── useBookStats.js
    │   └── useLocalStorage.js
    ├── pages/
    │   ├── Home/
    │   │   ├── Home.css
    │   │   └── Home.jsx
    │   ├── NotFound/
    │   │   ├── NotFound.css
    │   │   └── NotFound.jsx
    │   └── Stats/
    │       ├── Stats.css
    │       └── Stats.jsx
    ├── App.css
    ├── App.jsx
    ├── App.test.jsx
    ├── index.css
    ├── main.jsx
    └── setupTests.js
```

