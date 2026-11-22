"""Contoh inheritance sederhana."""


class Kendaraan:
    """Class induk kendaraan."""

    def bergerak(self):
        """Menampilkan perilaku umum kendaraan."""
        print("Kendaraan sedang bergerak.")


class Mobil(Kendaraan):
    """Class turunan kendaraan."""

    def bunyikan_klakson(self):
        """Menampilkan bunyi klakson."""
        print("Tin tin!")


mobil = Mobil()
mobil.bergerak()
mobil.bunyikan_klakson()
