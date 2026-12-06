"""Latihan 5: Polymorphism (Method Overriding, Duck Typing, dan Operator Overloading)."""


class MetodePembayaran:
    """Base class metode pembayaran."""

    def bayar(self, jumlah: int) -> str:
        """Memproses pembayaran sejumlah nominal tertentu."""
        raise NotImplementedError("Subclass wajib mengimplementasikan bayar().")


class TransferBank(MetodePembayaran):
    """Pembayaran melalui transfer bank."""

    def bayar(self, jumlah: int) -> str:
        """Mengembalikan rincian pembayaran via transfer bank."""
        return f"Transfer Bank berhasil sebesar Rp {jumlah:,} (admin Rp 2.500)"


class EWallet(MetodePembayaran):
    """Pembayaran melalui dompet digital."""

    def bayar(self, jumlah: int) -> str:
        """Mengembalikan rincian pembayaran via e-wallet."""
        return f"E-Wallet berhasil sebesar Rp {jumlah:,} (cashback 5%)"


class CryptoPayment:
    """Duck typing class: tidak mewarisi MetodePembayaran, namun punya method bayar()."""

    def bayar(self, jumlah: int) -> str:
        """Memproses pembayaran kripto secara polimorfik."""
        return f"CryptoPayment berhasil setara Rp {jumlah:,}"


class Dompet:
    """Demonstrasi operator overloading __add__ dan __eq__."""

    def __init__(self, saldo: int) -> None:
        """Menyimpan nilai saldo dompet."""
        self.saldo = saldo

    def __add__(self, other: "Dompet") -> "Dompet":
        """Menggabungkan saldo dua objek Dompet."""
        if not isinstance(other, Dompet):
            return NotImplemented
        return Dompet(self.saldo + other.saldo)

    def __eq__(self, other: object) -> bool:
        """Membandingkan kesamaan saldo antar Dompet."""
        if not isinstance(other, Dompet):
            return NotImplemented
        return self.saldo == other.saldo


if __name__ == "__main__":
    for metode in [TransferBank(), EWallet(), CryptoPayment()]:
        print(metode.bayar(100000))

    gabungan = Dompet(100000) + Dompet(50000)
    print(f"Total saldo dompet gabungan: Rp {gabungan.saldo:,}")

