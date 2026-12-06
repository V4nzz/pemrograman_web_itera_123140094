"""Program utama demonstrasi Sistem Manajemen Perpustakaan Sederhana (OOP).

Praktikum Pemrograman Web - Pertemuan 5 (Python OOP)
"""

from library import Library
from library_item import Book, LibraryItem, Magazine
from member import Member


def main() -> None:
    """Menjalankan skenario lengkap pengujian fitur dan 4 pilar OOP perpustakaan."""
    print("=" * 78)
    print("         SISTEM MANAJEMEN PERPUSTAKAAN SEDERHANA (PYTHON OOP)")
    print("=" * 78)

    perpustakaan = Library("Perpustakaan Teknik Informatika ITERA")

    # 1. Menambahkan koleksi heterogen (Book dan Magazine) ke dalam Library
    koleksi_awal = [
        Book("BK-001", "Clean Code", 2008, "Robert C. Martin", 464, "978-0132350884"),
        Book("BK-002", "Python Crash Course", 2023, "Eric Matthes", 552, "978-1718502703"),
        Book("BK-003", "Design Patterns", 1994, "Erich Gamma", 395, "978-0201633610"),
        Magazine("MG-001", "National Geographic ID", 2026, 214, "Kompas Gramedia"),
        Magazine("MG-002", "Tempo Edisi Teknologi", 2026, 48, "Tempo Media"),
    ]
    for item in koleksi_awal:
        perpustakaan.tambah_item(item)

    anggota = Member("MEM-094", "Ivan Nandira Mangunang")
    perpustakaan.daftar_anggota(anggota)

    print(f"\nPerpustakaan : {perpustakaan.name}")
    print(f"Total Koleksi: {perpustakaan.total_items} item\n")
    perpustakaan.tampilkan_katalog()

    # 2. Demonstrasi peminjaman & daftar item tersedia
    print("\n--- PROSES PEMINJAMAN ITEM ---")
    perpustakaan.pinjam_item("MEM-094", "BK-001")
    perpustakaan.pinjam_item("MEM-094", "MG-001")
    print(f"  Status Anggota: {anggota.get_ringkasan()}\n")
    perpustakaan.tampilkan_katalog(hanya_tersedia=True)

    # 3. Demonstrasi pencarian berdasarkan ID dan judul
    print("\n--- PENCARIAN ITEM ---")
    hasil_id = perpustakaan.cari_berdasarkan_id("BK-002")
    print(f"  Cari ID 'BK-002'      : {hasil_id.get_detail() if hasil_id else 'Tidak ditemukan'}")

    hasil_judul = perpustakaan.cari_berdasarkan_judul("tempo")
    print(f"  Cari Judul 'tempo'    : {len(hasil_judul)} item ditemukan")
    for item in hasil_judul:
        print(f"    -> {item.get_detail()}")

    # 4. Pengembalian item
    print("\n--- PROSES PENGEMBALIAN ITEM ---")
    perpustakaan.kembalikan_item("MEM-094", "BK-001")
    print(f"  Item 'BK-001' dikembalikan. Status baru: {perpustakaan.cari_berdasarkan_id('BK-001').status_label}")
    print(f"  Status Anggota: {anggota.get_ringkasan()}\n")

    # 5. Demonstrasi Polymorphism (hitung_denda berbeda antara Book dan Magazine)
    perpustakaan.simulasi_denda(hari_terlambat=3)

    # 6. Uji Enkapsulasi, Property Validation, & Abstract Class Enforcement
    print("\n--- VERIFIKASI KEAMANAN OOP (ABC & ENCAPSULATION) ---")
    try:
        LibraryItem("ERR-01", "Abstrak", 2026)  # type: ignore[abstract]
    except TypeError as err:
        print(f"  [OK] Abstract Class Guard : {err}")

    try:
        _ = perpustakaan.__koleksi  # type: ignore[attr-defined]
    except AttributeError as err:
        print(f"  [OK] Private Encapsulation: {err}")

    try:
        koleksi_awal[0].title = "   "
    except ValueError as err:
        print(f"  [OK] Property Setter Guard: {err}")

    print("=" * 78)


if __name__ == "__main__":
    main()

