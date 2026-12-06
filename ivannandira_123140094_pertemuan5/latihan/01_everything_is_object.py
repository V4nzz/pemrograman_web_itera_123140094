"""Latihan 1A: Demonstrasi filosofi 'Everything in Python is an Object'."""


def sapa(nama: str) -> str:
    """Mengembalikan sapaan sederhana untuk pengguna."""
    return f"Halo, {nama}!"


if __name__ == "__main__":
    angka = 42
    teks = "Python OOP"

    print(f"Tipe angka : {type(angka)}, class: {angka.__class__}")
    print(f"Tipe teks  : {type(teks)}, upper(): {teks.upper()}")
    print(f"Tipe fungsi: {type(sapa)}, id hex: {hex(id(sapa))}")
    print(f"Hasil panggil fungsi: {sapa('Ivan')}")

