# adalah dimana sifat suatu class yang mewarisi method atau properti dari class yang lain
# parent class > class yang mewarisi
# child class > class yang diwarisi oleh parent class
# child class akan mewarisi init dari parent akan tetapi tidak
# akan mewarisinya jika child memiliki init sendiri
# bisa menggunakan dua duanya menggunakan super()
import os
os.system("cls")

class pearson:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def tampil (self):
        print ('nama :',self.nama, ', umur:', self.umur )

class out (pearson):
    pass

x = pearson("elgin", 19)
print (x.nama)
print (x.umur, "\n")

y = out("elgin", 19)
print (y.nama)
print (y.umur)

x.tampil()
y.tampil()


class penjumlahan:
    def __init__(self, n, m):
        self.n = n
        self.m = m

    def hasil (self):
        return self.n + self.m

a = penjumlahan (1,7)
print ('Hasil penumlahan 1 dan 7 adalah', a.hasil())
