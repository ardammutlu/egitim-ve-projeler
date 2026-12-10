import random


def kelimeYazdir(kelime, adet):
    for i in range(adet):
        print(kelime)


def dikdortgen(kisaKenar, uzunKenar):
    alan = kisaKenar * uzunKenar
    cevre = 2 * (kisaKenar + uzunKenar)
    return alan, cevre


def yaziTura():
    sonuc = random.randint(0, 1)
    if sonuc == 0:
        return "yazı"
    else:
        return "tura"


def asalSayilar(baslangic, bitis):
    asallar = []
    for sayi in range(baslangic, bitis + 1):
        if sayi < 2:
            continue
        asalMi = True
        for i in range(2, sayi):
            if sayi % i == 0:
                asalMi = False
                break
        if asalMi:
            asallar.append(sayi)
    return asallar


def tamBolenler(sayi):
    bolenler = []
    for i in range(1, sayi + 1):
        if sayi % i == 0:
            bolenler.append(i)
    return bolenler


kelimeYazdir("merhaba", 3)

alan, cevre = dikdortgen(4, 6)
print(f"alan: {alan} çevre: {cevre}")

print(yaziTura())

print(asalSayilar(10, 50))

print(tamBolenler(36))
