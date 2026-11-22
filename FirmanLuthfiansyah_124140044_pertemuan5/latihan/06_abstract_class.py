"""Contoh abstract class."""

from abc import ABC, abstractmethod


class Bentuk(ABC):
    """Class dasar abstrak untuk bentuk geometri."""

    @abstractmethod
    def hitung_luas(self):
        """Menghitung luas bentuk."""
        raise NotImplementedError


class Persegi(Bentuk):
    """Bentuk persegi yang mengimplementasikan luas."""

    def __init__(self, sisi):
        self.sisi = sisi

    def hitung_luas(self):
        """Mengembalikan luas persegi."""
        return self.sisi ** 2


print(f"Luas: {Persegi(4).hitung_luas()}")
