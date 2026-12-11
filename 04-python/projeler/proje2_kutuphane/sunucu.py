import json
import os
import zmq

os.chdir(os.path.dirname(os.path.abspath(__file__)))


def veriyi_oku():
    with open("ornek.json", "r", encoding="utf-8") as dosya:
        return json.load(dosya)


def veriyi_kaydet(veri):
    with open("ornek.json", "w", encoding="utf-8") as dosya:
        json.dump(veri, dosya, indent=4, ensure_ascii=False)


def kitap_bul(veri, isbn):
    for kitap in veri["kitaplar"]:
        if kitap["isbn"] == isbn:
            return kitap
    return None


def listele(veri):
    return {"basarili": True, "kitaplar": veri["kitaplar"]}


def ara(veri, istek):
    kelime = istek["kelime"].lower()
    bulunanlar = []
    for kitap in veri["kitaplar"]:
        if kelime in kitap["ad"].lower() or kelime in kitap["yazar"].lower():
            bulunanlar.append(kitap)
    return {"basarili": True, "kitaplar": bulunanlar}


def ekle(veri, istek):
    ad = istek["ad"]
    yazar = istek["yazar"]
    isbn = istek["isbn"]
    adet = istek["adet"]

    if ad == "" or yazar == "" or isbn == "":
        return {"basarili": False, "hata": "Ad, yazar ve ISBN bos olamaz."}
    if adet <= 0:
        return {"basarili": False, "hata": "Adet 0'dan buyuk olmali."}
    if kitap_bul(veri, isbn) != None:
        return {"basarili": False, "hata": "Bu ISBN zaten kayitli."}

    yeni_kitap = {"ad": ad, "yazar": yazar, "isbn": isbn, "adet": adet, "mevcut": adet}
    veri["kitaplar"].append(yeni_kitap)
    veriyi_kaydet(veri)
    return {"basarili": True, "mesaj": "Kitap eklendi.", "kitap": yeni_kitap}


def odunc_al(veri, istek):
    isbn = istek["isbn"]
    kullanici = istek["kullanici"]

    if kullanici == "":
        return {"basarili": False, "hata": "Kullanici adi bos olamaz."}

    kitap = kitap_bul(veri, isbn)
    if kitap == None:
        return {"basarili": False, "hata": "Kitap bulunamadi."}
    if kitap["mevcut"] == 0:
        return {"basarili": False, "hata": "Bu kitabin hepsi odunc verilmis."}

    kitap["mevcut"] = kitap["mevcut"] - 1
    veri["oduncler"].append({"isbn": isbn, "kullanici": kullanici})
    veriyi_kaydet(veri)
    return {"basarili": True, "mesaj": kitap["ad"] + " odunc verildi.", "kitap": kitap}


def iade_et(veri, istek):
    isbn = istek["isbn"]
    kullanici = istek["kullanici"]

    for kayit in veri["oduncler"]:
        if kayit["isbn"] == isbn and kayit["kullanici"] == kullanici:
            veri["oduncler"].remove(kayit)
            kitap = kitap_bul(veri, isbn)
            kitap["mevcut"] = kitap["mevcut"] + 1
            veriyi_kaydet(veri)
            return {"basarili": True, "mesaj": kitap["ad"] + " iade edildi.", "kitap": kitap}

    return {"basarili": False, "hata": "Bu kullaniciya ait odunc kaydi yok."}


context = zmq.Context()
soket = context.socket(zmq.REP)
soket.bind("tcp://*:6789")
print("Sunucu 6789 portunda calisiyor...")

while True:
    mesaj = soket.recv_string()
    print("Gelen istek:", mesaj)

    try:
        istek = json.loads(mesaj)
        veri = veriyi_oku()
        islem = istek["islem"]

        if islem == "listele":
            cevap = listele(veri)
        elif islem == "ara":
            cevap = ara(veri, istek)
        elif islem == "ekle":
            cevap = ekle(veri, istek)
        elif islem == "odunc":
            cevap = odunc_al(veri, istek)
        elif islem == "iade":
            cevap = iade_et(veri, istek)
        else:
            cevap = {"basarili": False, "hata": "Boyle bir islem yok."}
    except Exception as hata:
        cevap = {"basarili": False, "hata": "Istek islenemedi: " + str(hata)}

    soket.send_string(json.dumps(cevap, ensure_ascii=False))
