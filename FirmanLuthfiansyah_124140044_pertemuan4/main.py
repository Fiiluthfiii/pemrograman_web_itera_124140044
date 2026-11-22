"""Program utama untuk menguji modul math_operations."""

import math_operations
from math_operations import celsius_ke_fahrenheit, luas_persegi


def tampilkan_hasil():
    """Menampilkan contoh penggunaan seluruh fungsi dalam modul."""
    print("=== Operasi Geometri ===")
    print(f"Luas persegi: {luas_persegi(5):.2f}")
    print(f"Luas persegi panjang: "
          f"{math_operations.luas_persegi_panjang(8, 4):.2f}")
    print(f"Luas lingkaran: {math_operations.luas_lingkaran(7):.2f}")
    print("\n=== Konversi Temperatur ===")
    print(f"25 Celsius ke Fahrenheit: {celsius_ke_fahrenheit(25):.2f}")
    print(f"25 Celsius ke Kelvin: "
          f"{math_operations.celsius_ke_kelvin(25):.2f}")


if __name__ == "__main__":
    tampilkan_hasil()
