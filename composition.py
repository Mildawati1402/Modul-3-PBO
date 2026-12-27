class Penulis:
    def __init__(self, nama):
        self.nama = nama

    def info_penulis(self):
        return f"Penulis: {self.nama}"

class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        self.penulis = penulis  # Composition

    def info_buku(self):
        return f"Buku '{self.judul}' ditulis oleh {self.penulis.nama}"

penulis_1 = Penulis("Andrea Hirata")
buku_1 = Buku("Laskar Pelangi", penulis_1)

print("Nama Penulis :", buku_1.penulis.nama)

print("Detail       :", buku_1.penulis.info_penulis())

print("Info Lengkap :", buku_1.info_buku())