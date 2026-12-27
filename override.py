import math


class Bentuk:
    def luas(self):
        return 0


class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi * self.sisi


class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return round(math.pi * (self.jari_jari ** 2), 2)


if __name__ == "__main__":
    b = Bentuk()
    p = Persegi(5)
    l = Lingkaran(7)

    print("Luas Bentuk dasar :", b.luas())
    print("Luas Persegi      :", p.luas())
    print("Luas Lingkaran     :", l.luas())

    print("\n--- Demonstrasi Polymorphism ---")
    daftar_bentuk = [b, p, l]
    for item in daftar_bentuk:
        print(f"{item.__class__.__name__} -> luas: {item.luas()}")