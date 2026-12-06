"""Latihan 4: Encapsulation, Access Modifiers, dan Dekorator @property."""


class RekeningBank:
    """Kelas rekening bank dengan enkapsulasi saldo private."""

    def __init__(self, nomor_rekening: str, pemilik: str, saldo_awal: int = 0) -> None:
        """Menginisialisasi data rekening."""
        self.nomor_rekening = nomor_rekening
        self._pemilik = pemilik
        self.__saldo = 0
        self.saldo = saldo_awal

    @property
    def saldo(self) -> int:
        """Getter saldo rekening."""
        return self.__saldo

    @saldo.setter
    def saldo(self, nilai: int) -> None:
        """Setter saldo dengan validasi non-negatif."""
        if not isinstance(nilai, (int, float)) or nilai < 0:
            raise ValueError("Saldo harus berupa angka non-negatif.")
        self.__saldo = int(nilai)

    def setor(self, nominal: int) -> None:
        """Menambahkan nominal positif ke saldo."""
        if nominal <= 0:
            raise ValueError("Nominal setor harus lebih dari nol.")
        self.__saldo += nominal


if __name__ == "__main__":
    rek = RekeningBank("001-994", "Ivan", 500000)
    rek.setor(250000)
    print(f"Saldo saat ini ({rek._pemilik}): Rp {rek.saldo:,}")

    try:
        _ = rek.__saldo  # type: ignore[attr-defined]
    except AttributeError as err:
        print(f"Akses private ditolak: {err}")

