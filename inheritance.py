class Person:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def info(self):
        return f"Person: {self.nama} ({self.umur} tahun)"


class Mahasiswa(Person):
    def __init__(self, nama, umur, nim):
        super().__init__(nama, umur)
        self.nim = nim

    def info(self):
        return f"Mahasiswa: {self.nama}, NIM: {self.nim} ({self.umur} tahun)"


if __name__ == "__main__":
    p = Person("Raka", 24)
    m = Mahasiswa("Milda", 20, "20251018")

    print(p.info())
    print(m.info())