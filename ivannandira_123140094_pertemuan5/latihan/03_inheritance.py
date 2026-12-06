"""Latihan 3: Inheritance, super(), Method Overriding, Multiple Inheritance & MRO."""


class Kendaraan:
    """Superclass umum untuk kendaraan."""

    def __init__(self, merek: str, model: str, tahun: int) -> None:
        """Menginisialisasi atribut dasar kendaraan."""
        self.merek = merek
        self.model = model
        self.tahun = tahun

    def deskripsi(self) -> str:
        """Mengembalikan deskripsi umum kendaraan."""
        return f"{self.merek} {self.model} ({self.tahun})"

    def klakson(self) -> str:
        """Mengembalikan bunyi klakson standar."""
        return "Tin!"


class Mobil(Kendaraan):
    """Subclass Kendaraan untuk kendaraan roda empat."""

    def __init__(self, merek: str, model: str, tahun: int, pintu: int = 4) -> None:
        """Memanggil constructor superclass dan menyimpan jumlah pintu."""
        super().__init__(merek, model, tahun)
        self.pintu = pintu

    def deskripsi(self) -> str:
        """Meng-override deskripsi dengan tambahan jumlah pintu."""
        return f"Mobil {super().deskripsi()} - {self.pintu} pintu"


class KomponenBaterai:
    """Mixin komponen baterai untuk kendaraan listrik."""

    def __init__(self, kapasitas_kwh: float) -> None:
        """Menyimpan kapasitas baterai dalam kWh."""
        self.kapasitas_kwh = kapasitas_kwh

    def info_baterai(self) -> str:
        """Mengembalikan informasi kapasitas baterai."""
        return f"Baterai {self.kapasitas_kwh} kWh"


class MobilListrik(Mobil, KomponenBaterai):
    """Multiple inheritance yang mewarisi Mobil dan KomponenBaterai."""

    def __init__(
        self, merek: str, model: str, tahun: int, kapasitas_kwh: float
    ) -> None:
        """Menginisialisasi Mobil dan KomponenBaterai secara eksplisit."""
        Mobil.__init__(self, merek, model, tahun)
        KomponenBaterai.__init__(self, kapasitas_kwh)


if __name__ == "__main__":
    ev = MobilListrik("Hyundai", "Ioniq 5", 2025, 72.6)
    print(ev.deskripsi())
    print(ev.info_baterai())
    print(f"isinstance(ev, Kendaraan): {isinstance(ev, Kendaraan)}")
    print(f"MRO: {[cls.__name__ for cls in MobilListrik.__mro__]}")

