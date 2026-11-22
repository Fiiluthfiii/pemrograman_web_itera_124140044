"""Demo sistem manajemen perpustakaan."""

from library import Perpustakaan
from library_item import Buku, Majalah


def jalankan_demo():
    """Menjalankan contoh penambahan, pencarian, dan status item."""
    perpustakaan = Perpustakaan()
    koleksi = [
        Buku("B001", "Belajar Python", "Andi Pratama", 2024),
        Majalah("M001", "Teknologi Masa Kini", 12, "Januari 2025"),
        Buku("B002", "Algoritma Dasar", "Citra Lestari", 2023),
        Majalah("M002", "Dunia Sains", 8, "Februari 2025"),
    ]

    print("=== KATALOG PERPUSTAKAAN ===")
    for item in koleksi:
        perpustakaan.tambah_item(item)
    perpustakaan.tampilkan_katalog()

    print("\n=== PENCARIAN BERDASARKAN JUDUL ===")
    perpustakaan.tampilkan_hasil_pencarian("python")

    print("\n=== PERUBAHAN STATUS ITEM ===")
    koleksi[0].pinjam()
    print(koleksi[0].ambil_detail())
    koleksi[0].kembalikan()
    print("Setelah dikembalikan:")
    print(koleksi[0].ambil_detail())


if __name__ == "__main__":
    jalankan_demo()
