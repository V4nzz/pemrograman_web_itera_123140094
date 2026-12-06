"""Program Penghitung Body Mass Index (BMI) Sederhana.

Praktikum Pemrograman Web - Pertemuan 4 (Soal 1)
"""


def hitung_bmi(berat_kg: float, tinggi_m: float) -> float:
    """Menghitung nilai Body Mass Index (BMI).

    Args:
        berat_kg (float): Berat badan dalam satuan kilogram (harus > 0).
        tinggi_m (float): Tinggi badan dalam satuan meter (harus > 0).

    Returns:
        float: Nilai hasil perhitungan BMI (berat / tinggi^2).

    Raises:
        ValueError: Jika berat_kg atau tinggi_m bernilai <= 0.
    """
    if berat_kg <= 0 or tinggi_m <= 0:
        raise ValueError("Berat badan dan tinggi badan harus lebih besar dari nol.")
    return berat_kg / (tinggi_m * tinggi_m)


def tentukan_kategori_bmi(bmi: float) -> str:
    """Menentukan kategori status berat badan berdasarkan nilai BMI.

    Args:
        bmi (float): Nilai Body Mass Index yang telah dihitung.

    Returns:
        str: Kategori status berat badan sesuai standar modul.
    """
    if bmi < 18.5:
        return "Berat badan kurang"
    elif bmi < 25.0:
        return "Berat badan normal"
    elif bmi < 30.0:
        return "Berat badan berlebih"
    else:
        return "Obesitas"


def minta_input_positif(prompt: str) -> float:
    """Meminta input angka desimal positif dari pengguna melalui terminal.

    Args:
        prompt (str): Teks pertanyaan yang ditampilkan ke pengguna.

    Returns:
        float: Nilai angka positif yang valid dari input pengguna.
    """
    while True:
        raw_value = input(prompt).strip().replace(",", ".")
        try:
            angka = float(raw_value)
            if angka <= 0:
                print("Input harus berupa angka lebih besar dari 0. Silakan coba lagi.")
                continue
            return angka
        except ValueError:
            print("Input tidak valid. Masukkan angka yang benar (contoh: 65 atau 1.72).")


def main() -> None:
    """Fungsi utama untuk menjalankan kalkulator BMI interaktif di terminal.

    Args:
        Tidak menerima argumen.

    Returns:
        None: Mencetak hasil perhitungan dan kategori BMI ke layar.
    """
    print("=" * 48)
    print("       PROGRAM PENGHITUNG BMI SEDERHANA")
    print("=" * 48)

    berat_badan = minta_input_positif("Masukkan berat badan (kg) : ")
    tinggi_badan = minta_input_positif("Masukkan tinggi badan (m) : ")

    nilai_bmi = hitung_bmi(berat_badan, tinggi_badan)
    kategori = tentukan_kategori_bmi(nilai_bmi)

    print("-" * 48)
    print(f"Berat Badan : {berat_badan:.2f} kg")
    print(f"Tinggi Badan: {tinggi_badan:.2f} m")
    print(f"Nilai BMI   : {nilai_bmi:.2f}")
    print(f"Kategori    : {kategori}")
    print("=" * 48)


if __name__ == "__main__":
    main()

