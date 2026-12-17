import os
os.system('cls')

class merek:
    def __init__(self, merek):
        self.merek = merek

class spes (merek):
    def __init__(self,mesin, warna, merek):
        self.mesin=mesin
        self.warna=warna
        super().__init__(merek)

mobil = spes('bensin', 'black', 'toyota')

print (mobil.mesin)
print (mobil.warna)
print (mobil.merek)