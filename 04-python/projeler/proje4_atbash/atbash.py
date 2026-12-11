import os
import time

os.chdir(os.path.dirname(os.path.abspath(__file__)))

kucuk_harfler = "abcçdefgğhıijklmnoöprsştuüvyz"
buyuk_harfler = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"


def atbash(metin):
    sonuc = ""
    for harf in metin:
        if harf in kucuk_harfler:
            sira = kucuk_harfler.index(harf)
            sonuc = sonuc + kucuk_harfler[len(kucuk_harfler) - 1 - sira]
        elif harf in buyuk_harfler:
            sira = buyuk_harfler.index(harf)
            sonuc = sonuc + buyuk_harfler[len(buyuk_harfler) - 1 - sira]
        else:
            sonuc = sonuc + harf
    return sonuc


def islem_yap(islem_adi, giris_dosyasi, cikis_dosyasi):
    with open(giris_dosyasi, "r", encoding="utf-8") as dosya:
        metin = dosya.read()

    baslangic = time.perf_counter()
    yeni_metin = atbash(metin)
    sure = time.perf_counter() - baslangic

    with open(cikis_dosyasi, "w", encoding="utf-8") as dosya:
        dosya.write(yeni_metin)

    with open("islem_raporu.txt", "a", encoding="utf-8") as rapor:
        rapor.write("Islem: " + islem_adi + "\n")
        rapor.write("Giris dosyasi: " + giris_dosyasi + "\n")
        rapor.write("Cikis dosyasi: " + cikis_dosyasi + "\n")
        rapor.write("Sure: " + str(sure) + " saniye\n")
        rapor.write("------------------------------\n")

    print(islem_adi, "tamamlandi. Sonuc", cikis_dosyasi, "dosyasina yazildi. Sure:", sure)


print("1- Sifrele")
print("2- Sifre coz")
print("3- Sifrele ve tekrar coz")
secim = input("Seciminiz: ")
dosya_adi = input("Okunacak dosyanin adi: ")

try:
    if secim == "1":
        islem_yap("Sifreleme", dosya_adi, "sifrelenmis.txt")
    elif secim == "2":
        islem_yap("Sifre Cozme", dosya_adi, "cozulen.txt")
    elif secim == "3":
        islem_yap("Sifreleme", dosya_adi, "sifrelenmis.txt")
        islem_yap("Sifre Cozme", "sifrelenmis.txt", "cozulen.txt")
    else:
        print("Gecersiz secim!")
except FileNotFoundError:
    print("Dosya bulunamadi!")
