"""Contoh encapsulation dengan atribut private."""


class Rekening:
    """Menyimpan saldo agar diubah melalui method yang aman."""

    def __init__(self, saldo_awal):
        self.__saldo = saldo_awal

    def setor(self, jumlah):
        """Menambah saldo rekening."""
        if jumlah > 0:
            self.__saldo += jumlah

    def lihat_saldo(self):
        """Mengembalikan saldo rekening."""
        return self.__saldo


rekening = Rekening(100000)
rekening.setor(50000)
print(f"Saldo: Rp{rekening.lihat_saldo()}")
