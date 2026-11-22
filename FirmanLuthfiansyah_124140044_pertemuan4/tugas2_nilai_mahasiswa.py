"""Program pengolahan data dan nilai mahasiswa."""


def hitung_nilai_akhir(mahasiswa):
    """Menghitung nilai akhir berdasarkan UTS, UAS, dan tugas."""
    return (
        0.30 * mahasiswa["nilai_uts"]
        + 0.40 * mahasiswa["nilai_uas"]
        + 0.30 * mahasiswa["nilai_tugas"]
    )


def tentukan_grade(nilai_akhir):
    """Menentukan grade A sampai E dari nilai akhir."""
    if nilai_akhir >= 80:
        return "A"
    if nilai_akhir >= 70:
        return "B"
    if nilai_akhir >= 60:
        return "C"
    if nilai_akhir >= 50:
        return "D"
    return "E"


def siapkan_data_mahasiswa():
    """Mengembalikan lima data mahasiswa untuk diproses."""
    return [
        {"nama": "Andi", "nim": "124140001", "nilai_uts": 80,
         "nilai_uas": 85, "nilai_tugas": 90},
        {"nama": "Budi", "nim": "124140002", "nilai_uts": 70,
         "nilai_uas": 75, "nilai_tugas": 80},
        {"nama": "Citra", "nim": "124140003", "nilai_uts": 90,
         "nilai_uas": 88, "nilai_tugas": 95},
        {"nama": "Dewi", "nim": "124140004", "nilai_uts": 65,
         "nilai_uas": 60, "nilai_tugas": 70},
        {"nama": "Eko", "nim": "124140005", "nilai_uts": 45,
         "nilai_uas": 50, "nilai_tugas": 55},
    ]


def tampilkan_data_mahasiswa(data_mahasiswa):
    """Menampilkan data mahasiswa, nilai akhir, dan grade."""
    print(f"{'Nama':<10} {'NIM':<12} {'Nilai Akhir':<12} Grade")
    print("-" * 45)
    for mahasiswa in data_mahasiswa:
        nilai_akhir = hitung_nilai_akhir(mahasiswa)
        mahasiswa["nilai_akhir"] = nilai_akhir
        mahasiswa["grade"] = tentukan_grade(nilai_akhir)
        print(
            f"{mahasiswa['nama']:<10} {mahasiswa['nim']:<12} "
            f"{nilai_akhir:<12.2f} {mahasiswa['grade']}"
        )


def tampilkan_nilai_tertinggi_dan_terendah(data_mahasiswa):
    """Menampilkan mahasiswa dengan nilai tertinggi dan terendah."""
    tertinggi = max(data_mahasiswa, key=lambda data: data["nilai_akhir"])
    terendah = min(data_mahasiswa, key=lambda data: data["nilai_akhir"])
    print(f"\nNilai tertinggi: {tertinggi['nama']} "
          f"({tertinggi['nilai_akhir']:.2f})")
    print(f"Nilai terendah: {terendah['nama']} "
          f"({terendah['nilai_akhir']:.2f})")


if __name__ == "__main__":
    data = siapkan_data_mahasiswa()
    tampilkan_data_mahasiswa(data)
    tampilkan_nilai_tertinggi_dan_terendah(data)

