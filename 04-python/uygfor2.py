urunler = [
    {"urunAdi":"Hp Victus", "fiyat": 32999},
    {"urunAdi":"Lenovo ThinkPad", "fiyat": 25499},
    {"urunAdi":"Apple Macbook", "fiyat": 49999},
    {"urunAdi":"Huawei Matebook", "fiyat": 26999},
    {"urunAdi":"Casper Nirvana", "fiyat": 20000}
]

for urun in urunler:
    print(f"{urun['urunAdi']} marka ürünün fiyatı {urun['fiyat']} Türk Lirası.")

toplam = 0
for urun in urunler:
    toplam += urun["fiyat"]
print(f"toplam: {toplam}")

for urun in urunler:
    if urun["fiyat"] >= 25000 and urun["fiyat"] <= 40000:
        print(urun["urunAdi"])

anahtarKelime = input("aranacak kelime: ")

for urun in urunler:
    if anahtarKelime.lower() in urun["urunAdi"].lower():
        print(urun["urunAdi"])
