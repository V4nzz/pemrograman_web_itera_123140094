"""Latihan 2: Class Attribute, Instance Attribute, self, __str__, dan __repr__."""


class Mahasiswa:
    """Model data mahasiswa dengan class attribute bersama."""

    universitas: str = "Institut Teknologi Sumatera"
    total_terdaftar: int = 0

    def __init__(self, nama: str, nim: str, ipk: float = 0.0) -> None:
        """Menginisialisasi instance attribute mahasiswa."""
        self.nama = nama
        self.nim = nim
        self.ipk = ipk
        self.daftar_matkul: list[str] = []
        Mahasiswa.total_terdaftar += 1

    def tambah_matkul(self, nama_matkul: str) -> None:
        """Menambahkan mata kuliah ke daftar mahasiswa."""
        self.daftar_matkul.append(nama_matkul)

    def __str__(self) -> str:
        """Representasi teks ramah pengguna."""
        return f"{self.nama} ({self.nim}) | {self.universitas} | IPK: {self.ipk:.2f}"

    def __repr__(self) -> str:
        """Representasi teknis untuk debugging."""
        return f"Mahasiswa(nama={self.nama!r}, nim={self.nim!r}, ipk={self.ipk!r})"


if __name__ == "__main__":
    mhs = Mahasiswa("Ivan Nandira", "123140094", 3.90)
    mhs.tambah_matkul("Pemrograman Web")
    print(str(mhs))
    print(repr(mhs))
    print(f"Total mahasiswa terdaftar: {Mahasiswa.total_terdaftar}")

