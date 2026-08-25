import math


class CalculatorEngine:
    """Mesin utama untuk operasi kalkulator."""

    # =========================
    # OPERASI DASAR
    # =========================

    @staticmethod
    def tambah(a: float, b: float) -> float:
        return a + b

    @staticmethod
    def kurang(a: float, b: float) -> float:
        return a - b

    @staticmethod
    def kali(a: float, b: float) -> float:
        return a * b

    @staticmethod
    def bagi(a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Tidak bisa membagi dengan nol.")

        return a / b

    # =========================
    # FPB
    # =========================

    @staticmethod
    def fpb(*args: int) -> int:
        """Menghitung FPB dari satu atau lebih bilangan."""

        if not args:
            raise ValueError("Masukkan minimal satu bilangan.")

        return math.gcd(*args)

    # =========================
    # KPK
    # =========================

    @staticmethod
    def kpk(*args: int) -> int:
        """Menghitung KPK dari satu atau lebih bilangan."""

        if not args:
            raise ValueError("Masukkan minimal satu bilangan.")

        return math.lcm(*args)

    # =========================
    # PANGKAT
    # =========================

    @staticmethod
    def pangkat(basis: float, eksponen: float) -> float:
        return math.pow(basis, eksponen)

    # =========================
    # AKAR KUADRAT
    # =========================

    @staticmethod
    def akar_kuadrat(n: float) -> float:
        if n < 0:
            raise ValueError(
                "Tidak dapat menghitung akar dari bilangan negatif."
            )

        return math.sqrt(n)

    # =========================
    # FAKTOR PRIMA
    # =========================

    @staticmethod
    def pohon_faktor(n: int) -> list[int]:
        """
        Menghasilkan faktor prima dari sebuah bilangan.

        Contoh:
        60 -> [2, 2, 3, 5]
        """

        if n < 2:
            raise ValueError(
                "Bilangan harus lebih besar atau sama dengan 2."
            )

        faktor = []
        pembagi = 2

        while n > 1:

            while n % pembagi == 0:
                faktor.append(pembagi)
                n //= pembagi

            pembagi += 1

        return faktor