ogrenciler = {
    101: {
        "Ad": "Arda",
        "Soyad" : "Mutluşahinoğlu",
        "DogumYili" : 2005,
        "Notlar": (40,80,90)
    },
    102: {
        "Ad": "Elif Yaren",
        "Soyad" : "Talaz",
        "DogumYili" : 2004,
        "Notlar": (80,80,80)
    },
    103: {
        "Ad": "Sıla",
        "Soyad" : "Mutluşahinoğlu",
        "DogumYili" : 1994,
        "Notlar": (70,70,70)
    }
}

ogrenciNo = int(input('öğrenci no: '))
ogrenci = ogrenciler[ogrenciNo]
ortalama = (ogrenci["Notlar"][0] + ogrenci["Notlar"][1] + ogrenci["Notlar"][2]) / 3

print(f"{ogrenciNo} numaralı {ogrenci["Ad"]} {ogrenci["Soyad"]} ismindeki öğrencinin yaşı {2026 - ogrenci["DogumYili"]} ve not ortalaması {ortalama}.")
