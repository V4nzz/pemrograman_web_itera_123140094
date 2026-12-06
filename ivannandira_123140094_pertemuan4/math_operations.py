"""Modul Matematika Sederhana untuk Geometri dan Konversi Suhu.

Praktikum Pemrograman Web - Pertemuan 4 (Soal 3A)
"""

PI: float = 3.14159


def _validasi_positif(nilai: float, nama_parameter: str) -> None:
    """Memastikan dimensi geometri bernilai lebih besar dari nol.

    Args:
        nilai (float): Nilai dimensi yang akan diperiksa.
        nama_parameter (str): Nama parameter untuk pesan kesalahan.

    Returns:
        None: Tidak mengembalikan nilai jika valid.

    Raises:
        ValueError: Jika nilai <= 0.
    """
    if nilai <= 0:
        raise ValueError(f"{nama_parameter} harus lebih besar dari nol.")


def luas_persegi(sisi: float) -> float:
    """Menghitung luas bangun datar persegi.

    Args:
        sisi (float): Panjang sisi persegi (> 0).

    Returns:
        float: Luas persegi (sisi * sisi).
    """
    _validasi_positif(sisi, "Sisi")
    return sisi * sisi


def keliling_persegi(sisi: float) -> float:
    """Menghitung keliling bangun datar persegi.

    Args:
        sisi (float): Panjang sisi persegi (> 0).

    Returns:
        float: Keliling persegi (4 * sisi).
    """
    _validasi_positif(sisi, "Sisi")
    return 4 * sisi


def luas_persegi_panjang(panjang: float, lebar: float) -> float:
    """Menghitung luas bangun datar persegi panjang.

    Args:
        panjang (float): Panjang sisi (> 0).
        lebar (float): Lebar sisi (> 0).

    Returns:
        float: Luas persegi panjang (panjang * lebar).
    """
    _validasi_positif(panjang, "Panjang")
    _validasi_positif(lebar, "Lebar")
    return panjang * lebar


def keliling_persegi_panjang(panjang: float, lebar: float) -> float:
    """Menghitung keliling bangun datar persegi panjang.

    Args:
        panjang (float): Panjang sisi (> 0).
        lebar (float): Lebar sisi (> 0).

    Returns:
        float: Keliling persegi panjang (2 * (panjang + lebar)).
    """
    _validasi_positif(panjang, "Panjang")
    _validasi_positif(lebar, "Lebar")
    return 2 * (panjang + lebar)


def luas_lingkaran(jari_jari: float) -> float:
    """Menghitung luas bangun datar lingkaran menggunakan konstanta PI.

    Args:
        jari_jari (float): Panjang jari-jari lingkaran (> 0).

    Returns:
        float: Luas lingkaran (PI * jari_jari^2).
    """
    _validasi_positif(jari_jari, "Jari-jari")
    return PI * (jari_jari ** 2)


def keliling_lingkaran(jari_jari: float) -> float:
    """Menghitung keliling bangun datar lingkaran menggunakan konstanta PI.

    Args:
        jari_jari (float): Panjang jari-jari lingkaran (> 0).

    Returns:
        float: Keliling lingkaran (2 * PI * jari_jari).
    """
    _validasi_positif(jari_jari, "Jari-jari")
    return 2 * PI * jari_jari


def celsius_ke_fahrenheit(celsius: float) -> float:
    """Mengonversi suhu dari skala Celsius ke skala Fahrenheit.

    Args:
        celsius (float): Nilai suhu dalam derajat Celsius.

    Returns:
        float: Nilai suhu ekuivalen dalam derajat Fahrenheit.
    """
    return (celsius * 9 / 5) + 32


def celsius_ke_kelvin(celsius: float) -> float:
    """Mengonversi suhu dari skala Celsius ke skala Kelvin.

    Args:
        celsius (float): Nilai suhu dalam derajat Celsius.

    Returns:
        float: Nilai suhu ekuivalen dalam satuan Kelvin.
    """
    return celsius + 273.15


if __name__ == "__main__":
    print(f"Pengujian internal modul math_operations (PI = {PI}):")
    print(f"Luas persegi sisi 5        = {luas_persegi(5)}")
    print(f"Keliling persegi sisi 5    = {keliling_persegi(5)}")
    print(f"100 C dalam Fahrenheit     = {celsius_ke_fahrenheit(100):.2f} F")
    print(f"100 C dalam Kelvin         = {celsius_ke_kelvin(100):.2f} K")

