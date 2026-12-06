"""Modul entitas anggota perpustakaan (Member) dengan enkapsulasi data pinjaman.

Praktikum Pemrograman Web - Pertemuan 5 (Python OOP)
"""

from library_item import LibraryItem


class Member:
    """Merepresentasikan anggota terdaftar di perpustakaan."""

    def __init__(self, member_id: str, name: str) -> None:
        """Menginisialisasi data anggota dan daftar item pinjaman private.

        Args:
            member_id (str): ID unik anggota (misal: 'MEM-001').
            name (str): Nama lengkap anggota.

        Raises:
            ValueError: Jika member_id atau name kosong.
        """
        if not member_id.strip():
            raise ValueError("ID anggota tidak boleh kosong.")

        self._member_id: str = member_id.strip()
        self._name: str = ""
        self.name = name
        self.__borrowed_items: list[LibraryItem] = []

    @property
    def member_id(self) -> str:
        """Mengembalikan ID unik anggota."""
        return self._member_id

    @property
    def name(self) -> str:
        """Mengembalikan nama anggota."""
        return self._name

    @name.setter
    def name(self, new_name: str) -> None:
        """Mengubah nama anggota dengan validasi tidak boleh kosong.

        Args:
            new_name (str): Nama baru anggota.

        Raises:
            ValueError: Jika new_name kosong atau hanya spasi.
        """
        if not isinstance(new_name, str) or not new_name.strip():
            raise ValueError("Nama anggota tidak boleh kosong.")
        self._name = new_name.strip()

    @property
    def borrowed_items(self) -> list[LibraryItem]:
        """Mengembalikan salinan daftar item yang sedang dipinjam anggota."""
        return list(self.__borrowed_items)

    def pinjam_item(self, item: LibraryItem) -> None:
        """Mencatat peminjaman item oleh anggota.

        Args:
            item (LibraryItem): Item perpustakaan yang dipinjam.

        Raises:
            TypeError: Jika argumen bukan instance LibraryItem.
        """
        if not isinstance(item, LibraryItem):
            raise TypeError("Objek yang dipinjam harus berupa LibraryItem.")
        item.pinjam()
        self.__borrowed_items.append(item)

    def kembalikan_item(self, item: LibraryItem) -> None:
        """Mencatat pengembalian item yang sebelumnya dipinjam anggota.

        Args:
            item (LibraryItem): Item yang dikembalikan.

        Raises:
            ValueError: Jika item tidak ada di daftar pinjaman anggota.
        """
        if item not in self.__borrowed_items:
            raise ValueError(
                f"Anggota '{self._name}' tidak sedang meminjam item '{item.title}'."
            )
        item.kembalikan()
        self.__borrowed_items.remove(item)

    def get_ringkasan(self) -> str:
        """Mengembalikan ringkasan identitas anggota dan jumlah item yang dipinjam."""
        return (
            f"[{self._member_id}] {self._name} - "
            f"Sedang meminjam {len(self.__borrowed_items)} item"
        )

    def __str__(self) -> str:
        """Representasi teks ramah pengguna untuk objek Member."""
        return self.get_ringkasan()

