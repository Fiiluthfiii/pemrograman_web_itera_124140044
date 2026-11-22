"""Contoh pembuatan class dan object."""


class Mahasiswa:
    """Menyimpan identitas mahasiswa."""

    def __init__(self, nama, nim):
        self.nama = nama
        self.nim = nim

    def tampilkan_identitas(self):
        """Menampilkan identitas mahasiswa."""
        print(f"{self.nama} - {self.nim}")


Mahasiswa("Firman", "124140044").tampilkan_identitas()
