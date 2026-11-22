"""Modul operasi luas bangun dan konversi temperatur."""

PI = 3.14159


def luas_persegi(sisi):
    """Menghitung luas persegi."""
    return sisi * sisi


def luas_persegi_panjang(panjang, lebar):
    """Menghitung luas persegi panjang."""
    return panjang * lebar


def luas_lingkaran(jari_jari):
    """Menghitung luas lingkaran."""
    return PI * jari_jari * jari_jari


def celsius_ke_fahrenheit(celsius):
    """Mengubah suhu Celsius menjadi Fahrenheit."""
    return (celsius * 9 / 5) + 32


def celsius_ke_kelvin(celsius):
    """Mengubah suhu Celsius menjadi Kelvin."""
    return celsius + 273.15

