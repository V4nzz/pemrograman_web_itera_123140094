"""Modul pengelola koleksi dan layanan perpustakaan (Library).

Praktikum Pemrograman Web - Pertemuan 5 (Python OOP)
"""

from library_item import LibraryItem
from member import Member


class Library:
    """Mengelola koleksi item, keanggotaan, pencarian, dan peminjaman perpustakaan."""

    def __init__(self, name: str) -> None:
        """Menginisialisasi instansi perpustakaan baru.

        Args:
            name (str): Nama perpustakaan.

        Raises:
            ValueError: Jika nama perpustakaan kosong.
        """
        if not name.strip():
            raise ValueError("Nama perpustakaan tidak boleh kosong.")

        self._name: str = name.strip()
        self.__koleksi: list[LibraryItem] = []
        self.__anggota: list[Member] = []

    @property
    def name(self) -> str:
        """Mengembalikan nama perpustakaan."""
        return self._name

    @property
    def total_items(self) -> int:
        """Mengembalikan jumlah seluruh item di dalam koleksi."""
        return len(self.__koleksi)

    @property
    def koleksi(self) -> list[LibraryItem]:
        """Mengembalikan salinan daftar koleksi untuk mencegah mutasi langsung."""
        return list(self.__koleksi)

    def tambah_item(self, item: LibraryItem) -> None:
        """Menambahkan item baru (Book/Magazine) ke dalam koleksi private.

        Args:
            item (LibraryItem): Instance turunan LibraryItem.

        Raises:
            TypeError: Jika item bukan turunan LibraryItem.
            ValueError: Jika item_id sudah terdaftar di koleksi.
        """
        if not isinstance(item, LibraryItem):
            raise TypeError("Hanya objek turunan LibraryItem yang dapat ditambahkan.")
        if self.cari_berdasarkan_id(item.item_id) is not None:
            raise ValueError(f"Item dengan ID '{item.item_id}' sudah terdaftar.")

        self.__koleksi.append(item)

    def daftar_anggota(self, member: Member) -> None:
        """Mendaftarkan anggota baru ke perpustakaan.

        Args:
            member (Member): Objek anggota yang didaftarkan.

        Raises:
            TypeError: Jika argumen bukan instance Member.
            ValueError: Jika member_id sudah terdaftar.
        """
        if not isinstance(member, Member):
            raise TypeError("Objek anggota harus bertipe Member.")
        if any(m.member_id == member.member_id for m in self.__anggota):
            raise ValueError(f"Anggota dengan ID '{member.member_id}' sudah ada.")

        self.__anggota.append(member)

    def get_item_tersedia(self) -> list[LibraryItem]:
        """Mengembalikan daftar seluruh item yang berstatus tersedia."""
        return [item for item in self.__koleksi if not item.is_borrowed]

    def tampilkan_katalog(self, hanya_tersedia: bool = False) -> None:
        """Mencetak katalog item secara polimorfik menggunakan method get_detail().

        Args:
            hanya_tersedia (bool): Jika True, hanya menampilkan item yang tersedia.
        """
        daftar = self.get_item_tersedia() if hanya_tersedia else self.__koleksi
        judul_katalog = (
            "KATALOG ITEM TERSEDIA" if hanya_tersedia else "KATALOG LENGKAP PERPUSTAKAAN"
        )

        print(f"--- {judul_katalog} ({len(daftar)} item) ---")
        if not daftar:
            print("    (Belum ada item yang sesuai)")
            return

        for idx, item in enumerate(daftar, start=1):
            print(f"  {idx}. [{item.kategori}] {item.get_detail()}")

    def cari_berdasarkan_id(self, item_id: str) -> LibraryItem | None:
        """Mencari satu item di koleksi berdasarkan ID (case-insensitive).

        Args:
            item_id (str): ID item yang dicari.

        Returns:
            LibraryItem | None: Objek item jika ditemukan, atau None jika tidak ada.
        """
        target = item_id.strip().lower()
        for item in self.__koleksi:
            if item.item_id.lower() == target:
                return item
        return None

    def cari_berdasarkan_judul(self, kata_kunci: str) -> list[LibraryItem]:
        """Mencari item yang judulnya mengandung kata kunci (case-insensitive).

        Args:
            kata_kunci (str): Potongan kata judul yang dicari.

        Returns:
            list[LibraryItem]: Daftar item yang cocok.
        """
        keyword = kata_kunci.strip().lower()
        if not keyword:
            return []
        return [item for item in self.__koleksi if keyword in item.title.lower()]

    def _cari_anggota(self, member_id: str) -> Member | None:
        """Helper internal untuk mencari anggota berdasarkan member_id."""
        target = member_id.strip().lower()
        for anggota in self.__anggota:
            if anggota.member_id.lower() == target:
                return anggota
        return None

    def pinjam_item(self, member_id: str, item_id: str) -> None:
        """Memproses peminjaman item oleh anggota terdaftar.

        Args:
            member_id (str): ID anggota peminjam.
            item_id (str): ID item yang akan dipinjam.

        Raises:
            ValueError: Jika anggota atau item tidak ditemukan.
        """
        anggota = self._cari_anggota(member_id)
        if anggota is None:
            raise ValueError(f"Anggota dengan ID '{member_id}' tidak ditemukan.")

        item = self.cari_berdasarkan_id(item_id)
        if item is None:
            raise ValueError(f"Item dengan ID '{item_id}' tidak ditemukan.")

        anggota.pinjam_item(item)

    def kembalikan_item(self, member_id: str, item_id: str) -> None:
        """Memproses pengembalian item dari anggota ke perpustakaan.

        Args:
            member_id (str): ID anggota yang mengembalikan.
            item_id (str): ID item yang dikembalikan.

        Raises:
            ValueError: Jika anggota atau item tidak ditemukan.
        """
        anggota = self._cari_anggota(member_id)
        if anggota is None:
            raise ValueError(f"Anggota dengan ID '{member_id}' tidak ditemukan.")

        item = self.cari_berdasarkan_id(item_id)
        if item is None:
            raise ValueError(f"Item dengan ID '{item_id}' tidak ditemukan.")

        anggota.kembalikan_item(item)

    def simulasi_denda(self, hari_terlambat: int) -> None:
        """Mendemonstrasikan polimorfisme method hitung_denda() pada koleksi heterogen.

        Args:
            hari_terlambat (int): Simulasi jumlah hari keterlambatan.
        """
        print(f"--- SIMULASI DENDA KETERLAMBATAN ({hari_terlambat} HARI) ---")
        for item in self.__koleksi:
            denda = item.hitung_denda(hari_terlambat)
            print(
                f"  - [{item.kategori:<7}] {item.title:<28} -> Rp {denda:,}".replace(
                    ",", "."
                )
            )

