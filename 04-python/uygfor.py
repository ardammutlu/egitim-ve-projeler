sayilar = [3,5,7,2,12,32,45]

for sayi in sayilar:
    print(sayi)

for sayi in sayilar:
    if sayi % 3 == 0:
        print(sayi)

toplam = 0
for sayi in sayilar:
    toplam += sayi
print(toplam)

urunler = ["samsung s24","samsung s22","iphone 15","iphone 14"]

for urun in urunler:
    if "iphone" in urun:
        print(urun)

adet = 0
for urun in urunler:
    if "samsung" in urun:
        adet += 1
print(adet)
