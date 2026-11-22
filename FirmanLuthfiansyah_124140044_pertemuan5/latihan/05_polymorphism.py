"""Contoh polymorphism dengan method yang sama."""


class Kucing:
    """Hewan yang bersuara meong."""

    def bersuara(self):
        """Mengembalikan suara kucing."""
        return "Meong"


class Anjing:
    """Hewan yang bersuara guk."""

    def bersuara(self):
        """Mengembalikan suara anjing."""
        return "Guk guk"


for hewan in (Kucing(), Anjing()):
    print(hewan.bersuara())
