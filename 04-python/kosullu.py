benzin = 39.35
dizel = 41.71
lpg = 20.28

yakitTipi = input("yakıt tipi (benzin/dizel/lpg): ")
mesafe = float(input("mesafe (km): "))
tuketim = float(input("100 km'de kaç litre yakıyor: "))

litre = mesafe * tuketim / 100

if yakitTipi == "benzin":
    masraf = litre * benzin
    print(f"{mesafe} km için yakıt masrafı: {round(masraf, 2)} TL")
elif yakitTipi == "dizel":
    masraf = litre * dizel
    print(f"{mesafe} km için yakıt masrafı: {round(masraf, 2)} TL")
elif yakitTipi == "lpg":
    masraf = litre * lpg
    print(f"{mesafe} km için yakıt masrafı: {round(masraf, 2)} TL")
else:
    print("yanlış yakıt tipi girdiniz")

yazili1 = float(input("1. yazılı: "))
yazili2 = float(input("2. yazılı: "))
sozlu = float(input("sözlü: "))

ortalama = (yazili1 + yazili2 + sozlu) / 3

if ortalama >= 0 and ortalama < 25:
    degerlendirme = 0
elif ortalama >= 25 and ortalama < 45:
    degerlendirme = 1
elif ortalama >= 45 and ortalama < 55:
    degerlendirme = 2
elif ortalama >= 55 and ortalama < 70:
    degerlendirme = 3
elif ortalama >= 70 and ortalama < 85:
    degerlendirme = 4
elif ortalama >= 85 and ortalama <= 100:
    degerlendirme = 5
else:
    degerlendirme = "geçersiz not"

print(f"ortalama: {round(ortalama, 2)} değerlendirme: {degerlendirme}")
