ogrenciler = []

n = int(input("kaç öğrenci eklenecek: "))

i = 1
while i <= n:
    ogrenciNo = input(f"{i}. öğrenci no: ")
    ogrenciAdi = input(f"{i}. öğrenci adı: ")
    ogrenciSoyad = input(f"{i}. öğrenci soyadı: ")

    ogrenci = {
        "ogrenciNo": ogrenciNo,
        "ogrenciAdi": ogrenciAdi,
        "ogrenciSoyad": ogrenciSoyad
    }
    ogrenciler.append(ogrenci)
    i += 1

for ogrenci in ogrenciler:
    print(f"{ogrenci['ogrenciNo']} - {ogrenci['ogrenciAdi']} {ogrenci['ogrenciSoyad']}")
