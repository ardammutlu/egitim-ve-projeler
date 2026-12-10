sayi1 = int(input("sayı 1:"))
sayi2 = int(input("sayı 2:"))

sonuc = (sayi1 > sayi2)
print(f"{sayi1} {sayi2} den büyük {sonuc}")

sayi = int(input("sayı: "))
sonuc = (sayi % 2 == 0)
print(f"sayı çift: {sonuc}")

not1 = int(input("1. not: "))
not2 = int(input("2. not: "))
not3 = int(input("3. not: "))

ortalama = (not1 + not2 + not3) / 3
sonuc = (ortalama >= 50)
print(f"not ortalaması: {ortalama} başarılı: {sonuc}")
