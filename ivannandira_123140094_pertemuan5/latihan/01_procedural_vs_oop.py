"""Latihan 1B: Perbandingan pendekatan Prosedural vs OOP."""


def perbarui_ipk_prosedural(data: dict, ipk_baru: float) -> None:
    """Memperbarui IPK pada dictionary tanpa enkapsulasi."""
    data["ipk"] = ipk_baru


class Mahasiswa:
    """Representasi mahasiswa dengan validasi IPK terenkapsulasi."""

    def __init__(self, nama: str, nim: str, ipk: float = 0.0) -> None:
        """Menginisialisasi objek Mahasiswa."""
        self.nama = nama
        self.nim = nim
        self._ipk = 0.0
        self.update_ipk(ipk)

    def update_ipk(self, ipk_baru: float) -> None:
        """Memperbarui IPK dengan validasi rentang 0.0 hingga 4.0."""
        if not (0.0 <= ipk_baru <= 4.0):
            raise ValueError("IPK harus berada pada rentang 0.0 - 4.0.")
        self._ipk = ipk_baru

    def cetak_profil(self) -> str:
        """Mengembalikan ringkasan profil mahasiswa."""
        return f"{self.nama} ({self.nim}) - IPK: {self._ipk:.2f}"


if __name__ == "__main__":
    mhs_dict = {"nama": "Budi", "ipk": 3.2}
    perbarui_ipk_prosedural(mhs_dict, 99.0)  # Rentan nilai tidak valid
    print(f"Prosedural (tanpa guard): {mhs_dict}")

    mhs_oop = Mahasiswa("Ivan", "123140094", 3.85)
    print(f"OOP Valid: {mhs_oop.cetak_profil()}")

