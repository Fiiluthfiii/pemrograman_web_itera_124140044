"""Class dasar dan turunan untuk item perpustakaan."""

from abc import ABC, abstractmethod


class ItemPerpustakaan(ABC):
    """Class abstrak yang menjadi dasar semua item perpustakaan."""

    def __init__(self, id_item, judul):
        """Menyimpan identitas item dan status ketersediaannya."""
        self.id_item = id_item
        self.judul = judul
        self._tersedia = True

    @property
    def tersedia(self):
        """Mengembalikan status ketersediaan item."""
        return self._tersedia

    def pinjam(self):
        """Mengubah status item menjadi sedang dipinjam."""
        if not self._tersedia:
            return False
        self._tersedia = False
        return True

    def kembalikan(self):
        """Mengubah status item menjadi tersedia."""
        self._tersedia = True

    @abstractmethod
    def ambil_detail(self):
        """Mengembalikan detail khusus dari setiap jenis item."""
        raise NotImplementedError


class Buku(ItemPerpustakaan):
    """Item perpustakaan berupa buku."""

    def __init__(self, id_item, judul, penulis, tahun_terbit):
        super().__init__(id_item, judul)
        self.__penulis = penulis
        self.tahun_terbit = tahun_terbit

    @property
    def penulis(self):
        """Mengambil nama penulis buku."""
        return self.__penulis

    def ambil_detail(self):
        """Mengembalikan detail buku sebagai teks."""
        status = "Tersedia" if self.tersedia else "Dipinjam"
        return (
            f"Buku | ID: {self.id_item} | {self.judul} | "
            f"Penulis: {self.penulis} | Tahun: {self.tahun_terbit} | "
            f"Status: {status}"
        )


class Majalah(ItemPerpustakaan):
    """Item perpustakaan berupa majalah."""

    def __init__(self, id_item, judul, nomor_edisi, bulan_terbit):
        super().__init__(id_item, judul)
        self.__nomor_edisi = nomor_edisi
        self.bulan_terbit = bulan_terbit

    @property
    def nomor_edisi(self):
        """Mengambil nomor edisi majalah."""
        return self.__nomor_edisi

    def ambil_detail(self):
        """Mengembalikan detail majalah sebagai teks."""
        status = "Tersedia" if self.tersedia else "Dipinjam"
        return (
            f"Majalah | ID: {self.id_item} | {self.judul} | "
            f"Edisi: {self.nomor_edisi} | Terbit: {self.bulan_terbit} | "
            f"Status: {status}"
        )
