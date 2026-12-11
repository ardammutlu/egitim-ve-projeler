import json
import os
import time

os.chdir(os.path.dirname(os.path.abspath(__file__)))


def dosyayi_oku(dosya_adi):
    with open(dosya_adi, "r", encoding="utf-8") as dosya:
        veri = json.load(dosya)
    kume1 = set(veri["liste1"])
    kume2 = set(veri["liste2"])
    return kume1, kume2


dosya_adi = input("JSON dosyasinin adini giriniz: ")

try:
    a, b = dosyayi_oku(dosya_adi)
except FileNotFoundError:
    print("Dosya bulunamadi!")
    exit()
except KeyError:
    print("Dosyada 'liste1' ve 'liste2' olmali!")
    exit()
except json.JSONDecodeError:
    print("Dosya JSON formatinda degil!")
    exit()

print("A kumesi:", a)
print("B kumesi:", b)

baslangic = time.perf_counter()
birlesim = a.union(b)
birlesim_suresi = time.perf_counter() - baslangic

baslangic = time.perf_counter()
kesisim = a.intersection(b)
kesisim_suresi = time.perf_counter() - baslangic

baslangic = time.perf_counter()
fark_a_b = a.difference(b)
fark_a_b_suresi = time.perf_counter() - baslangic

baslangic = time.perf_counter()
fark_b_a = b.difference(a)
fark_b_a_suresi = time.perf_counter() - baslangic

print("Birlesim:", birlesim, "sure:", birlesim_suresi)
print("Kesisim:", kesisim, "sure:", kesisim_suresi)
print("A - B:", fark_a_b, "sure:", fark_a_b_suresi)
print("B - A:", fark_b_a, "sure:", fark_b_a_suresi)

sonuclar = {
    "birlesim": {"sonuc": list(birlesim), "sure": birlesim_suresi},
    "kesisim": {"sonuc": list(kesisim), "sure": kesisim_suresi},
    "fark_A_B": {"sonuc": list(fark_a_b), "sure": fark_a_b_suresi},
    "fark_B_A": {"sonuc": list(fark_b_a), "sure": fark_b_a_suresi}
}

with open("sonuclar.json", "w", encoding="utf-8") as dosya:
    json.dump(sonuclar, dosya, indent=4)

print("Sonuclar sonuclar.json dosyasina kaydedildi.")
