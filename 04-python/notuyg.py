def harfNotu(ortalama):
    if ortalama >= 90:
        return "AA"
    elif ortalama >= 85:
        return "BA"
    elif ortalama >= 80:
        return "BB"
    elif ortalama >= 75:
        return "CB"
    elif ortalama >= 70:
        return "CC"
    elif ortalama >= 65:
        return "DC"
    elif ortalama >= 60:
        return "DD"
    elif ortalama >= 50:
        return "FD"
    else:
        return "FF"


def ortalamaHesapla(satir):
    satir = satir.strip()
    adSoyad, notlar = satir.split(":")
    notListesi = notlar.split(",")

    not1 = int(notListesi[0])
    not2 = int(notListesi[1])
    not3 = int(notListesi[2])

    ortalama = (not1 + not2 + not3) / 3
    return f"{adSoyad}: {round(ortalama, 2)} -> {harfNotu(ortalama)}\n"


def notGir():
    ad = input("öğrenci adı: ")
    soyad = input("öğrenci soyadı: ")
    not1 = input("1. not: ")
    not2 = input("2. not: ")
    not3 = input("3. not: ")

    with open("sinav_notlari.txt", "a", encoding="utf-8") as file:
        file.write(f"{ad} {soyad}:{not1},{not2},{not3}\n")

    print("Not kaydedildi.")


def ortalamalariGoster():
    try:
        with open("sinav_notlari.txt", "r", encoding="utf-8") as file:
            for satir in file:
                print(ortalamaHesapla(satir), end="")
    except FileNotFoundError:
        print("Henüz not girilmemiş.")


def notlariKayitEt():
    try:
        with open("sinav_notlari.txt", "r", encoding="utf-8") as file:
            sonuclar = []
            for satir in file:
                sonuclar.append(ortalamaHesapla(satir))

        with open("sonuclar.txt", "w", encoding="utf-8") as file:
            for sonuc in sonuclar:
                file.write(sonuc)

        print("Sonuçlar sonuclar.txt dosyasına kaydedildi.")
    except FileNotFoundError:
        print("Henüz not girilmemiş.")


while True:
    islem = input("\n1- Not Gir\n2- Ortalamaları Göster\n3- Notları Kayıt Et\n4- Çıkış\nSeçiminiz: ")

    if islem == "1":
        notGir()
    elif islem == "2":
        ortalamalariGoster()
    elif islem == "3":
        notlariKayitEt()
    elif islem == "4":
        print("Çıkış yapıldı.")
        break
    else:
        print("Yanlış seçim yaptınız.")
