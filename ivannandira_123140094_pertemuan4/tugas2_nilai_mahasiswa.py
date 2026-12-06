"""Program Pengelolaan Data Nilai Mahasiswa.

Praktikum Pemrograman Web - Pertemuan 4 (Soal 2)
"""

DATA_MAHASISWA = [
    {
        "nama": "Ivan Nandira Mangunang",
        "nim": "123140094",
        "nilai_uts": 86,
        "nilai_uas": 90,
        "nilai_tugas": 88,
    },
    {
        "nama": "Siti Aisyah Putri",
        "nim": "123140012",
        "nilai_uts": 74,
        "nilai_uas": 78,
        "nilai_tugas": 80,
    },
    {
        "nama": "Budi Santoso",
        "nim": "123140045",
        "nilai_uts": 62,
        "nilai_uas": 68,
        "nilai_tugas": 65,
    },
    {
        "nama": "Raka Pratama",
        "nim": "123140078",
        "nilai_uts": 52,
        "nilai_uas": 58,
        "nilai_tugas": 54,
    },
    {
        "nama": "Dina Kartika",
        "nim": "123140103",
        "nilai_uts": 40,
        "nilai_uas": 45,
        "nilai_tugas": 48,
    },
    {
        "nama": "Fajar Nugroho",
        "nim": "123140119",
        "nilai_uts": 80,
        "nilai_uas": 84,
        "nilai_tugas": 82,
    },
]


def hitung_nilai_akhir(
    nilai_uts: float, nilai_uas: float, nilai_tugas: float
) -> float:
    """Menghitung nilai akhir mahasiswa berdasarkan bobot komponen nilai.

    Bobot: 30% UTS + 40% UAS + 30% Tugas.

    Args:
        nilai_uts (float): Skor Ujian Tengah Semester.
        nilai_uas (float): Skor Ujian Akhir Semester.
        nilai_tugas (float): Skor rata-rata tugas.

    Returns:
        float: Nilai akhir mahasiswa setelah pembobotan.
    """
    return (0.30 * nilai_uts) + (0.40 * nilai_uas) + (0.30 * nilai_tugas)


def tentukan_grade(nilai_akhir: float) -> str:
    """Mengonversi nilai akhir angka menjadi grade huruf A sampai E.

    Args:
        nilai_akhir (float): Nilai akhir mahasiswa (rentang 0-100).

    Returns:
        str: Grade huruf ('A', 'B', 'C', 'D', atau 'E').
    """
    if nilai_akhir >= 80:
        return "A"
    elif nilai_akhir >= 70:
        return "B"
    elif nilai_akhir >= 60:
        return "C"
    elif nilai_akhir >= 50:
        return "D"
    else:
        return "E"


def proses_data_mahasiswa(daftar_mahasiswa: list[dict]) -> list[dict]:
    """Menghitung nilai akhir dan grade untuk setiap mahasiswa secara immutable.

    Args:
        daftar_mahasiswa (list[dict]): Daftar dictionary data mahasiswa.

    Returns:
        list[dict]: Daftar baru berisi data mahasiswa lengkap dengan nilai_akhir dan grade.
    """
    hasil = []
    for mhs in daftar_mahasiswa:
        nilai_akhir = hitung_nilai_akhir(
            mhs["nilai_uts"], mhs["nilai_uas"], mhs["nilai_tugas"]
        )
        grade = tentukan_grade(nilai_akhir)
        hasil.append(
            {
                **mhs,
                "nilai_akhir": nilai_akhir,
                "grade": grade,
            }
        )
    return hasil


def cari_nilai_ekstrem(daftar_hasil: list[dict]) -> tuple[dict, dict]:
    """Mencari mahasiswa dengan nilai akhir tertinggi dan terendah.

    Args:
        daftar_hasil (list[dict]): Daftar hasil pengolahan nilai mahasiswa.

    Returns:
        tuple[dict, dict]: Pasangan (mahasiswa_tertinggi, mahasiswa_terendah).

    Raises:
        ValueError: Jika daftar_hasil kosong.
    """
    if not daftar_hasil:
        raise ValueError("Daftar data mahasiswa tidak boleh kosong.")

    tertinggi = max(daftar_hasil, key=lambda item: item["nilai_akhir"])
    terendah = min(daftar_hasil, key=lambda item: item["nilai_akhir"])
    return tertinggi, terendah


def tampilkan_tabel(daftar_hasil: list[dict]) -> None:
    """Mencetak rekapitulasi data nilai mahasiswa dalam format tabel rapi di terminal.

    Args:
        daftar_hasil (list[dict]): Daftar data mahasiswa yang sudah memuat nilai_akhir dan grade.

    Returns:
        None: Menampilkan tabel ke konsol.
    """
    garis = (
        "+----+-----------+------------------------+-------+-------+-------+-------------+-------+"
    )
    print(garis)
    print(
        f"| {'No':<2} | {'NIM':<9} | {'Nama':<22} | {'UTS':>5} | {'UAS':>5} | {'Tugas':>5} | {'Nilai Akhir':>11} | {'Grade':^5} |"
    )
    print(garis)

    for indeks, mhs in enumerate(daftar_hasil, start=1):
        print(
            f"| {indeks:<2} | {mhs['nim']:<9} | {mhs['nama']:<22} | "
            f"{mhs['nilai_uts']:>5.1f} | {mhs['nilai_uas']:>5.1f} | {mhs['nilai_tugas']:>5.1f} | "
            f"{mhs['nilai_akhir']:>11.2f} | {mhs['grade']:^5} |"
        )

    print(garis)


def main() -> None:
    """Fungsi utama untuk mengolah dan menampilkan tabel serta statistik nilai mahasiswa.

    Args:
        Tidak menerima argumen.

    Returns:
        None: Mencetak tabel nilai, rata-rata kelas, serta nilai tertinggi dan terendah.
    """
    print("=" * 89)
    print("                         DATA REKAPITULASI NILAI MAHASISWA")
    print("=" * 89)

    daftar_hasil = proses_data_mahasiswa(DATA_MAHASISWA)
    tampilkan_tabel(daftar_hasil)

    tertinggi, terendah = cari_nilai_ekstrem(daftar_hasil)
    rata_rata = sum(item["nilai_akhir"] for item in daftar_hasil) / len(daftar_hasil)

    print(f"Total Mahasiswa : {len(daftar_hasil)}")
    print(f"Rata-rata Kelas : {rata_rata:.2f}")
    print(
        f"Nilai Tertinggi : {tertinggi['nama']} ({tertinggi['nim']}) - "
        f"{tertinggi['nilai_akhir']:.2f} (Grade {tertinggi['grade']})"
    )
    print(
        f"Nilai Terendah  : {terendah['nama']} ({terendah['nim']}) - "
        f"{terendah['nilai_akhir']:.2f} (Grade {terendah['grade']})"
    )
    print("=" * 89)


if __name__ == "__main__":
    main()

