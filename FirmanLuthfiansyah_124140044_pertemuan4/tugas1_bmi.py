"""Program sederhana untuk menghitung Body Mass Index (BMI)."""


def tentukan_kategori_bmi(bmi):
    """Menentukan kategori berdasarkan nilai BMI."""
    if bmi < 18.5:
        return "Berat badan kurang"
    if bmi < 25:
        return "Berat badan normal"
    if bmi < 30:
        return "Berat badan berlebih"
    return "Obesitas"


def hitung_bmi(berat, tinggi):
    """Menghitung BMI dari berat badan (kg) dan tinggi badan (m)."""
    return berat / (tinggi * tinggi)


def jalankan_program():
    """Membaca input pengguna dan menampilkan hasil BMI."""
    berat = float(input("Masukkan berat badan (kg): "))
    tinggi = float(input("Masukkan tinggi badan (m): "))

    if berat <= 0 or tinggi <= 0:
        print("Berat dan tinggi harus lebih besar dari 0.")
        return

    bmi = hitung_bmi(berat, tinggi)
    print(f"Nilai BMI: {bmi:.2f}")
    print(f"Kategori: {tentukan_kategori_bmi(bmi)}")


if __name__ == "__main__":
    jalankan_program()

