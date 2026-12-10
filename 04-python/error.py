liste = ["1","3","5","20b","abc","10a","60"]

for x in liste:
    try:
        sonuc = int(x)
        print(sonuc)
    except ValueError:
        continue

while True:
    giris = input("sayı (çıkmak için q): ")

    if giris == "q" or giris == "quit":
        break

    try:
        sayi = float(giris)
        print(f"girilen sayı: {sayi}")
    except ValueError:
        print("geçersiz sayı")


def get(d, key):
    try:
        return d[key]
    except KeyError:
        return None


urun = {"urunAdi":"samsung s10"}

print(get(urun, "fiyat"))
print(get(urun, "urunAdi"))
