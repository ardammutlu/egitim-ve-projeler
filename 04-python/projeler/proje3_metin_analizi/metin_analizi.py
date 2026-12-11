import os
import time

os.chdir(os.path.dirname(os.path.abspath(__file__)))

NOKTALAMA = ".,!?;:\"'()-…"


def kelimeleri_ayir(metin):
    kelimeler = []
    for parca in metin.split():
        kelime = parca.strip(NOKTALAMA).lower()
        if kelime != "":
            kelimeler.append(kelime)
    return kelimeler


def cumle_say(metin):
    metin = metin.replace("!", ".").replace("?", ".")
    sayi = 0
    for cumle in metin.split("."):
        if cumle.strip() != "":
            sayi = sayi + 1
    return sayi


def en_sik_kelime(kelimeler):
    sayilar = {}
    for kelime in kelimeler:
        if kelime in sayilar:
            sayilar[kelime] = sayilar[kelime] + 1
        else:
            sayilar[kelime] = 1

    en_sik = ""
    en_cok = 0
    for kelime in sayilar:
        if sayilar[kelime] > en_cok:
            en_sik = kelime
            en_cok = sayilar[kelime]
    return en_sik, en_cok


def kelime_ara(metin, aranan):
    sayi = 0
    for kelime in kelimeleri_ayir(metin):
        if kelime == aranan.lower():
            sayi = sayi + 1
    return sayi


def kelime_degistir(metin, eski, yeni):
    yeni_satirlar = []
    degisen = 0
    for satir in metin.split("\n"):
        yeni_parcalar = []
        for parca in satir.split(" "):
            kelime = parca.strip(NOKTALAMA)
            if kelime != "" and kelime.lower() == eski.lower():
                parca = parca.replace(kelime, yeni)
                degisen = degisen + 1
            yeni_parcalar.append(parca)
        yeni_satirlar.append(" ".join(yeni_parcalar))
    return "\n".join(yeni_satirlar), degisen


print("1- Metni kendim yazacagim")
print("2- Metni .txt dosyasindan okuyacagim")
secim = input("Seciminiz: ")

if secim == "2":
    dosya_adi = input("Dosya adi: ")
    try:
        with open(dosya_adi, "r", encoding="utf-8") as dosya:
            metin = dosya.read()
    except FileNotFoundError:
        print("Dosya bulunamadi!")
        exit()
else:
    dosya_adi = "Kullanici girisi"
    metin = input("Metni giriniz: ")

baslangic = time.perf_counter()
kelimeler = kelimeleri_ayir(metin)
toplam_kelime = len(kelimeler)
cumle_sayisi = cumle_say(metin)
if toplam_kelime > 0:
    en_sik, en_sik_sayi = en_sik_kelime(kelimeler)
    toplam_harf = 0
    for kelime in kelimeler:
        toplam_harf = toplam_harf + len(kelime)
    ortalama = toplam_harf / toplam_kelime
else:
    en_sik, en_sik_sayi = "-", 0
    ortalama = 0
analiz_suresi = time.perf_counter() - baslangic

print("\nToplam kelime sayisi:", toplam_kelime)
print("En sik kullanilan kelime:", en_sik, "(", en_sik_sayi, "kez )")
print("Cumle sayisi:", cumle_sayisi)
print("Ortalama kelime uzunlugu:", round(ortalama, 2))

aranan = input("\nAranacak kelime: ")
baslangic = time.perf_counter()
eslesme = kelime_ara(metin, aranan)
arama_suresi = time.perf_counter() - baslangic
print(aranan, "kelimesi metinde", eslesme, "kez geciyor.")

yeni_kelime = "-"
degisen = 0
degistirme_suresi = 0
if eslesme > 0:
    cevap = input("Bu kelimeyi degistirmek ister misiniz? (e/h): ")
    if cevap == "e":
        yeni_kelime = input("Yeni kelime: ")
        baslangic = time.perf_counter()
        metin, degisen = kelime_degistir(metin, aranan, yeni_kelime)
        degistirme_suresi = time.perf_counter() - baslangic

        with open("suanki_metin.txt", "w", encoding="utf-8") as dosya:
            dosya.write(metin)
        print(degisen, "kelime degistirildi. Yeni metin suanki_metin.txt dosyasina kaydedildi.")

with open("operation_report.txt", "w", encoding="utf-8") as rapor:
    rapor.write("ISLEM RAPORU\n")
    rapor.write("Kaynak: " + dosya_adi + "\n\n")
    rapor.write("Toplam kelime sayisi: " + str(toplam_kelime) + "\n")
    rapor.write("En sik kullanilan kelime: " + en_sik + " (" + str(en_sik_sayi) + " kez)\n")
    rapor.write("Cumle sayisi: " + str(cumle_sayisi) + "\n")
    rapor.write("Ortalama kelime uzunlugu: " + str(round(ortalama, 2)) + "\n\n")
    rapor.write("Aranan kelime: " + aranan + "\n")
    rapor.write("Eslesme sayisi: " + str(eslesme) + "\n")
    rapor.write("Yeni kelime: " + yeni_kelime + "\n")
    rapor.write("Degistirilen kelime sayisi: " + str(degisen) + "\n\n")
    rapor.write("Analiz suresi: " + str(analiz_suresi) + " saniye\n")
    rapor.write("Arama suresi: " + str(arama_suresi) + " saniye\n")
    rapor.write("Degistirme suresi: " + str(degistirme_suresi) + " saniye\n")

print("Rapor operation_report.txt dosyasina yazildi.")
