class Laptop:
    def __init__(self, merk):
        self.merk = merk

    def nyalakan(self):
        return f"Laptop {self.merk} menyala dan menampilkan desktop."


class Smartphone:
    def __init__(self, merk):
        self.merk = merk

    def nyalakan(self):
        return f"Smartphone {self.merk} menyala dengan getaran dan layar kunci."

# Fungsi duck typing
def tes_nyala(obj):
    print(obj.nyalakan())


if __name__ == "__main__":
    laptop = Laptop("ASUS")
    smartphone = Smartphone("Samsung")

    tes_nyala(laptop)
    tes_nyala(smartphone)