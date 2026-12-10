a, b, c = 4, 8, (12, 2)

sayi1 = int(input("sayı 1: "))
sayi2 = int(input("sayı 2: "))

carpim = sayi1 * sayi2
toplam = a + b + (c[0] + c[1])

sonuc = carpim - toplam
print(sonuc)

sonuc = (c[0] + c[1]) // b
print(sonuc)

sonuc = (a + b + c[0] + c[1]) % 7
print(sonuc)

sonuc = b ** a
print(sonuc)

a, *b, c = (2,4,6,8,13)
sonuc = c ** 3
print(sonuc)

a, b, *c = (2,4,6,8,13)
sonuc = c[0] + c[1] + c[2]
print(sonuc)
