"""Modul item perpustakaan berbasis Abstract Base Class dan Inheritance.

Praktikum Pemrograman Web - Pertemuan 5 (Python OOP)
"""

from abc import ABC, abstractmethod


class LibraryItem(ABC):
    """Abstract base class yang merepresentasikan item umum di perpustakaan."""

    def __init__(self, item_id: str, title: str, year: int) -> None:
        """Menginisialisasi atribut dasar item perpustakaan.

        Args:
            item_id (str): Kode identitas unik item (misal: 'BK-001').
            title (str): Judul buku atau majalah (tidak boleh kosong).
            year (int): Tahun terbit item.

        Raises:
            ValueError: Jika item_id kosong, title kosong, atau year <= 0.
        """
        if not item_id.strip():
            raise ValueError("ID item tidak boleh kosong.")
        if year <= 0:
            raise ValueError("Tahun terbit harus lebih besar dari nol.")

        self._item_id: str = item_id.strip()
        self._title: str = ""
        self.title = title  # Melalui setter untuk validasi terpusat
        self._year: int = year
        self.__is_borrowed: bool = False  # Atribut private untuk enkapsulasi status

    @property
    def item_id(self) -> str:
        """Mengembalikan ID unik item perpustakaan."""
        return self._item_id

    @property
    def title(self) -> str:
        """Mengembalikan judul item perpustakaan."""
        return self._title

    @title.setter
    def title(self, new_title: str) -> None:
        """Memperbarui judul item dengan validasi tidak boleh kosong.

        Args:
            new_title (str): Judul baru item.

        Raises:
            ValueError: Jika new_title kosong atau hanya spasi.
        """
        if not isinstance(new_title, str) or not new_title.strip():
            raise ValueError("Judul item tidak boleh kosong.")
        self._title = new_title.strip()

    @property
    def year(self) -> int:
        """Mengembalikan tahun terbit item."""
        return self._year

    @property
    def is_borrowed(self) -> bool:
        """Menunjukkan apakah item sedang dipinjam."""
        return self.__is_borrowed

    @is_borrowed.setter
    def is_borrowed(self, status: bool) -> None:
        """Mengubah status peminjaman item dengan validasi tipe boolean.

        Args:
            status (bool): True jika dipinjam, False jika tersedia.

        Raises:
            TypeError: Jika status bukan bertipe bool.
        """
        if not isinstance(status, bool):
            raise TypeError("Status peminjaman harus bertipe bool.")
        self.__is_borrowed = status

    @property
    def status_label(self) -> str:
        """Mengembalikan label status ketersediaan yang mudah dibaca."""
        return "Dipinjam" if self.__is_borrowed else "Tersedia"

    @property
    @abstractmethod
    def kategori(self) -> str:
        """Abstract property yang mengembalikan nama kategori item."""

    @abstractmethod
    def get_detail(self) -> str:
        """Abstract method untuk menampilkan ringkasan detail spesifik item.

        Returns:
            str: String informasi lengkap item.
        """

    @abstractmethod
    def hitung_denda(self, hari_terlambat: int) -> int:
        """Abstract method untuk menghitung denda keterlambatan pengembalian.

        Args:
            hari_terlambat (int): Jumlah hari keterlambatan.

        Returns:
            int: Total nominal denda dalam Rupiah.
        """

    def pinjam(self) -> None:
        """Menandai item sebagai sedang dipinjam jika masih tersedia.

        Raises:
            ValueError: Jika item sudah berstatus dipinjam.
        """
        if self.__is_borrowed:
            raise ValueError(f"Item '{self._title}' sedang dipinjam.")
        self.__is_borrowed = True

    def kembalikan(self) -> None:
        """Mengembalikan status item menjadi tersedia.

        Raises:
            ValueError: Jika item memang belum dipinjam.
        """
        if not self.__is_borrowed:
            raise ValueError(f"Item '{self._title}' tidak sedang dipinjam.")
        self.__is_borrowed = False

    def __str__(self) -> str:
        """Representasi teks ramah pengguna untuk objek LibraryItem."""
        return f"[{self._item_id}] {self.kategori}: {self._title} ({self._year}) - {self.status_label}"

    def __repr__(self) -> str:
        """Representasi teknis objek untuk keperluan debugging."""
        return (
            f"{self.__class__.__name__}(item_id={self._item_id!r}, "
            f"title={self._title!r}, year={self._year!r})"
        )


class Book(LibraryItem):
    """Subclass LibraryItem yang merepresentasikan koleksi buku."""

    TARIF_DENDA_HARIAN: int = 2000

    def __init__(
        self,
        item_id: str,
        title: str,
        year: int,
        author: str,
        pages: int,
        isbn: str,
    ) -> None:
        """Menginisialisasi objek Book dengan atribut tambahan khusus buku.

        Args:
            item_id (str): ID unik buku.
            title (str): Judul buku.
            year (int): Tahun terbit.
            author (str): Nama penulis buku.
            pages (int): Jumlah halaman buku (> 0).
            isbn (str): Nomor ISBN buku.

        Raises:
            ValueError: Jika author/isbn kosong atau pages <= 0.
        """
        super().__init__(item_id, title, year)
        if not author.strip():
            raise ValueError("Nama penulis tidak boleh kosong.")
        if pages <= 0:
            raise ValueError("Jumlah halaman harus lebih besar dari nol.")
        if not isbn.strip():
            raise ValueError("ISBN tidak boleh kosong.")

        self._author: str = author.strip()
        self._pages: int = pages
        self._isbn: str = isbn.strip()

    @property
    def author(self) -> str:
        """Mengembalikan nama penulis buku."""
        return self._author

    @property
    def pages(self) -> int:
        """Mengembalikan jumlah halaman buku."""
        return self._pages

    @property
    def isbn(self) -> str:
        """Mengembalikan nomor ISBN buku."""
        return self._isbn

    @property
    def kategori(self) -> str:
        """Mengembalikan kategori item yaitu 'Buku'."""
        return "Buku"

    def get_detail(self) -> str:
        """Mengembalikan detail lengkap buku dalam format satu baris terstruktur."""
        return (
            f"[{self._item_id}] {self._title} | Penulis: {self._author} | "
            f"Hal: {self._pages} | ISBN: {self._isbn} | {self.status_label}"
        )

    def hitung_denda(self, hari_terlambat: int) -> int:
        """Menghitung denda keterlambatan buku (Rp 2.000 per hari).

        Args:
            hari_terlambat (int): Jumlah hari terlambat.

        Returns:
            int: Nominal denda dalam Rupiah.
        """
        if hari_terlambat <= 0:
            return 0
        return hari_terlambat * self.TARIF_DENDA_HARIAN


class Magazine(LibraryItem):
    """Subclass LibraryItem yang merepresentasikan koleksi majalah."""

    TARIF_DENDA_HARIAN: int = 1000

    def __init__(
        self,
        item_id: str,
        title: str,
        year: int,
        issue_number: int,
        publisher: str,
    ) -> None:
        """Menginisialisasi objek Magazine dengan nomor edisi dan penerbit.

        Args:
            item_id (str): ID unik majalah.
            title (str): Nama/judul majalah.
            year (int): Tahun terbit.
            issue_number (int): Nomor edisi terbitan (> 0).
            publisher (str): Nama penerbit majalah.

        Raises:
            ValueError: Jika issue_number <= 0 atau publisher kosong.
        """
        super().__init__(item_id, title, year)
        if issue_number <= 0:
            raise ValueError("Nomor edisi majalah harus lebih besar dari nol.")
        if not publisher.strip():
            raise ValueError("Nama penerbit tidak boleh kosong.")

        self._issue_number: int = issue_number
        self._publisher: str = publisher.strip()

    @property
    def issue_number(self) -> int:
        """Mengembalikan nomor edisi majalah."""
        return self._issue_number

    @property
    def publisher(self) -> str:
        """Mengembalikan nama penerbit majalah."""
        return self._publisher

    @property
    def kategori(self) -> str:
        """Mengembalikan kategori item yaitu 'Majalah'."""
        return "Majalah"

    def get_detail(self) -> str:
        """Mengembalikan detail lengkap majalah dalam format satu baris terstruktur."""
        return (
            f"[{self._item_id}] {self._title} | Edisi #{self._issue_number} | "
            f"Penerbit: {self._publisher} ({self._year}) | {self.status_label}"
        )

    def hitung_denda(self, hari_terlambat: int) -> int:
        """Menghitung denda keterlambatan majalah (Rp 1.000 per hari).

        Args:
            hari_terlambat (int): Jumlah hari terlambat.

        Returns:
            int: Nominal denda dalam Rupiah.
        """
        if hari_terlambat <= 0:
            return 0
        return hari_terlambat * self.TARIF_DENDA_HARIAN

