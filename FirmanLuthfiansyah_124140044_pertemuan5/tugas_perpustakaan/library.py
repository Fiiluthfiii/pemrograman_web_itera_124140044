"""Class untuk menyimpan dan mengelola koleksi perpustakaan."""


class Perpustakaan:
    """Mengelola koleksi item perpustakaan."""

    def __init__(self):
        """Membuat koleksi item kosong."""
        self.__koleksi = []

    def tambah_item(self, item):
        """Menambahkan item baru jika ID-nya belum digunakan."""
        if self.cari_item(item.id_item):
            return False
        self.__koleksi.append(item)
        return True

    def tampilkan_katalog(self):
        """Menampilkan detail semua item yang ada di katalog."""
        if not self.__koleksi:
            print("Katalog masih kosong.")
            return
        for nomor, item in enumerate(self.__koleksi, start=1):
            print(f"{nomor}. {item.ambil_detail()}")

    def cari_item(self, kata_kunci):
        """Mencari item berdasarkan ID atau sebagian judul."""
        kata_kunci = str(kata_kunci).lower()
        return [
            item for item in self.__koleksi
            if kata_kunci in item.id_item.lower()
            or kata_kunci in item.judul.lower()
        ]

    def tampilkan_hasil_pencarian(self, kata_kunci):
        """Mencetak hasil pencarian berdasarkan ID atau judul."""
        hasil = self.cari_item(kata_kunci)
        if not hasil:
            print(f"Item dengan kata kunci '{kata_kunci}' tidak ditemukan.")
            return
        for item in hasil:
            print(item.ambil_detail())
