ardaHesap = {
    "ad": "Arda Mutluşahinoğlu",
    "hesapNo": "13245678",
    "bakiye": 3000,
    "ekHesap": 2000
}


def paraCekme(hesap, miktar):
    print(f"Merhaba {hesap['ad']}")

    if hesap["bakiye"] >= miktar:
        hesap["bakiye"] -= miktar
        print("Paranızı alabilirsiniz.")
        bakiyeSorgula(hesap)
    else:
        toplam = hesap["bakiye"] + hesap["ekHesap"]

        if toplam >= miktar:
            ekHesapKullanimi = input("Ek hesap kullanılsın mı (e/h): ")

            if ekHesapKullanimi == "e":
                ekHesapKullanilacakMiktar = miktar - hesap["bakiye"]
                hesap["bakiye"] = 0
                hesap["ekHesap"] -= ekHesapKullanilacakMiktar
                print("Paranızı alabilirsiniz.")
                bakiyeSorgula(hesap)
            else:
                print(f"{hesap['hesapNo']} nolu hesabınızda {hesap['bakiye']} TL bulunmaktadır.")
        else:
            print("Üzgünüz, bakiyeniz yetersiz.")
            bakiyeSorgula(hesap)


def paraYatirma(hesap, miktar):
    hesap["bakiye"] += miktar
    print(f"{miktar} TL hesabınıza yatırıldı.")
    bakiyeSorgula(hesap)


def bakiyeSorgula(hesap):
    print(f"{hesap['hesapNo']} nolu hesabınızda {hesap['bakiye']} TL bulunmaktadır. Ek hesap limitiniz ise {hesap['ekHesap']} TL'dir.")


def menu(hesap):
    while True:
        print("\n1- Para Çekme\n2- Para Yatırma\n3- Bakiye Sorgula\n4- Çıkış")
        secim = input("Seçiminiz: ")

        if secim == "1":
            miktar = int(input("Çekmek istediğiniz tutar: "))
            paraCekme(hesap, miktar)
        elif secim == "2":
            miktar = int(input("Yatırmak istediğiniz tutar: "))
            paraYatirma(hesap, miktar)
        elif secim == "3":
            bakiyeSorgula(hesap)
        elif secim == "4":
            print("İyi günler dileriz.")
            break
        else:
            print("Yanlış seçim yaptınız.")


menu(ardaHesap)
