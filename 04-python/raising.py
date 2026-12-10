def faktoriyel(x):
    if type(x) != int:
        raise TypeError("sadece tam sayı girebilirsiniz")
    if x < 0:
        raise ValueError("negatif sayının faktöriyeli olmaz")

    sonuc = 1
    for i in range(1, x + 1):
        sonuc *= i
    return sonuc


for x in [5, -3, "abc", 2.5]:
    try:
        print(f"{x}! = {faktoriyel(x)}")
    except (TypeError, ValueError) as hata:
        print(f"{x} için hata: {hata}")


def parolaKontrol(parola):
    turkceKarakterler = "çÇğĞıİöÖşŞüÜ"

    for harf in parola:
        if harf in turkceKarakterler:
            raise ValueError("parola Türkçe karakter içeremez")

    return parola


parola = input("parola: ")

try:
    parolaKontrol(parola)
    print("geçerli parola")
except ValueError as hata:
    print(hata)
