"""Latihan 6: Abstract Class dan Abstract Method dengan modul abc."""

from abc import ABC, abstractmethod
import math


class Shape(ABC):
    """Abstract base class untuk seluruh bangun datar."""

    @abstractmethod
    def luas(self) -> float:
        """Menghitung luas bangun datar."""

    @abstractmethod
    def keliling(self) -> float:
        """Menghitung keliling bangun datar."""

    def cetak_laporan(self) -> str:
        """Concrete method yang memanggil abstract method secara polimorfik."""
        return f"{self.__class__.__name__} -> Luas: {self.luas():.2f}, Keliling: {self.keliling():.2f}"


class PersegiPanjang(Shape):
    """Implementasi konkrit Shape untuk persegi panjang."""

    def __init__(self, panjang: float, lebar: float) -> None:
        """Menginisialisasi panjang dan lebar."""
        self.panjang = panjang
        self.lebar = lebar

    def luas(self) -> float:
        """Mengembalikan luas persegi panjang."""
        return self.panjang * self.lebar

    def keliling(self) -> float:
        """Mengembalikan keliling persegi panjang."""
        return 2 * (self.panjang + self.lebar)


class Lingkaran(Shape):
    """Implementasi konkrit Shape untuk lingkaran."""

    def __init__(self, jari_jari: float) -> None:
        """Menginisialisasi jari-jari lingkaran."""
        self.jari_jari = jari_jari

    def luas(self) -> float:
        """Mengembalikan luas lingkaran."""
        return math.pi * (self.jari_jari ** 2)

    def keliling(self) -> float:
        """Mengembalikan keliling lingkaran."""
        return 2 * math.pi * self.jari_jari


if __name__ == "__main__":
    for bangun in [PersegiPanjang(10, 4), Lingkaran(7)]:
        print(bangun.cetak_laporan())

    try:
        Shape()  # type: ignore[abstract]
    except TypeError as err:
        print(f"Abstract class tidak dapat diinstansiasi: {err}")

