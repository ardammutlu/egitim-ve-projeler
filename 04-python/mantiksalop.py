yas = int(input("yaşınız: "))
veliIzni = input("veli izni var mı (e/h): ") == "e"

sonuc = (yas >= 18) or veliIzni
print(f"işte çalışabilir: {sonuc}")

dersNotu = int(input("ders notu: "))

sonuc = (dersNotu >= 50) and (dersNotu <= 100)
print(f"geçti: {sonuc}")

not1 = int(input("1. not: "))
not2 = int(input("2. not: "))
not3 = int(input("3. not: "))

ortalama = (not1 + not2 + not3) / 3
zayifYok = (not1 >= 50) and (not2 >= 50) and (not3 >= 50)

sonuc = (ortalama >= 70) and zayifYok
print(f"teşekkür belgesi alabilir: {sonuc}")

mezuniyet = input("mezuniyet (önlisans/lisans/lise): ")
sigara = input("sigara kullanıyor musunuz (e/h): ") == "e"

sonuc = (mezuniyet == "önlisans" or mezuniyet == "lisans") and not sigara
print(f"işe girebilir: {sonuc}")

kullaniciAdi = "ardamutlu"
email = "arda@ornek.com"
parola = "12345"

girisAdi = input("username ya da email: ")
girisParola = input("parola: ")

sonuc = (girisAdi == kullaniciAdi or girisAdi == email) and (girisParola == parola)
print(f"giriş başarılı: {sonuc}")
