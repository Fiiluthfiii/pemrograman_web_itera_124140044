"""Perbandingan fungsi biasa dan object sederhana."""


def sapa(nama):
    """Mengembalikan sapaan untuk nama tertentu."""
    return f"Halo, {nama}!"


class Orang:
    """Contoh object yang menyimpan data nama."""

    def __init__(self, nama):
        self.nama = nama

    def sapa(self):
        """Mengembalikan sapaan dari object."""
        return f"Halo, saya {self.nama}!"


print(sapa("Andi"))
print(Orang("Budi").sapa())
