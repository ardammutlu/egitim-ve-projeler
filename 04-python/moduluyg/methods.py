from db import urunler


def urunEkle(urunAdi, fiyat):
    yeniId = len(urunler) + 1
    urunler.append({"id": yeniId, "urunAdi": urunAdi, "fiyat": fiyat})
    print(f"{urunAdi} eklendi.")


def urunGuncelle(id, urunAdi, fiyat):
    for urun in urunler:
        if urun["id"] == id:
            urun["urunAdi"] = urunAdi
            urun["fiyat"] = fiyat
            print(f"{id} numaralı ürün güncellendi.")
            return
    print(f"{id} numaralı ürün bulunamadı.")


def urunleriGetir():
    for urun in urunler:
        print(f"{urun['id']} - {urun['urunAdi']}: {urun['fiyat']} TL")
