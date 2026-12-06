"""Program Utama Pengujian Modul math_operations.

Praktikum Pemrograman Web - Pertemuan 4 (Soal 3B)
Menerapkan beberapa cara import modul:
1. import math_operations
2. import math_operations as mo
3. from math_operations import ...
"""

import math_operations
import math_operations as mo
from math_operations import (
    celsius_ke_fahrenheit,
    celsius_ke_kelvin,
    keliling_lingkaran,
    luas_lingkaran,
)


def tampilkan_kalkulasi_geometri() -> None:
    """Menguji seluruh fungsi luas dan keliling dari modul math_operations.

    Args:
        Tidak menerima argumen.

    Returns:
        None: Mencetak hasil perhitungan geometri ke terminal.
    """
    sisi_persegi = 6.0
    panjang_pp, lebar_pp = 12.0, 5.0
    jari_jari_lingkaran = 7.0

    print("[1] Perhitungan Geometri Datar")
    print(f"    Konstanta PI Modul        : {math_operations.PI}")
    print("-" * 56)
    print(f"    Persegi (sisi = {sisi_persegi:.1f} cm)")
    print(f"      - Luas                  : {math_operations.luas_persegi(sisi_persegi):.2f} cm^2")
    print(f"      - Keliling              : {math_operations.keliling_persegi(sisi_persegi):.2f} cm")

    print(f"    Persegi Panjang (p = {panjang_pp:.1f} cm, l = {lebar_pp:.1f} cm)")
    print(f"      - Luas                  : {mo.luas_persegi_panjang(panjang_pp, lebar_pp):.2f} cm^2")
    print(f"      - Keliling              : {mo.keliling_persegi_panjang(panjang_pp, lebar_pp):.2f} cm")

    print(f"    Lingkaran (r = {jari_jari_lingkaran:.1f} cm)")
    print(f"      - Luas                  : {luas_lingkaran(jari_jari_lingkaran):.2f} cm^2")
    print(f"      - Keliling              : {keliling_lingkaran(jari_jari_lingkaran):.2f} cm")


def tampilkan_konversi_suhu() -> None:
    """Menguji seluruh fungsi konversi suhu dari modul math_operations.

    Args:
        Tidak menerima argumen.

    Returns:
        None: Mencetak tabel hasil konversi suhu Celsius ke Fahrenheit dan Kelvin.
    """
    sampel_suhu_c = [0.0, 25.0, 36.5, 100.0]

    print("\n[2] Konversi Suhu (Celsius -> Fahrenheit & Kelvin)")
    print("-" * 56)
    print(f"    {'Celsius (C)':>12} | {'Fahrenheit (F)':>16} | {'Kelvin (K)':>14}")
    print("-" * 56)

    for suhu_c in sampel_suhu_c:
        suhu_f = celsius_ke_fahrenheit(suhu_c)
        suhu_k = celsius_ke_kelvin(suhu_c)
        print(f"    {suhu_c:>12.2f} | {suhu_f:>16.2f} | {suhu_k:>14.2f}")


def main() -> None:
    """Fungsi utama program yang memanggil seluruh pengujian modul math_operations.

    Args:
        Tidak menerima argumen.

    Returns:
        None: Menampilkan hasil lengkap pengujian modul ke layar.
    """
    print("=" * 56)
    print("       DEMONSTRASI MODUL MATEMATIKA (math_operations)")
    print("=" * 56)
    tampilkan_kalkulasi_geometri()
    tampilkan_konversi_suhu()
    print("=" * 56)


if __name__ == "__main__":
    main()

