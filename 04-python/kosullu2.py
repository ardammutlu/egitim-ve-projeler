yazili1 = float(input("1. yazılı: "))
yazili2 = float(input("2. yazılı: "))
sozlu = float(input("sözlü: "))

ortalama = (yazili1 + yazili2 + sozlu) / 3

if 0 <= ortalama < 25:
    print(f"ortalama: {round(ortalama, 2)} => 0")
elif 25 <= ortalama < 45:
    print(f"ortalama: {round(ortalama, 2)} => 1")
elif 45 <= ortalama < 55:
    print(f"ortalama: {round(ortalama, 2)} => 2")
elif 55 <= ortalama < 70:
    print(f"ortalama: {round(ortalama, 2)} => 3")
elif 70 <= ortalama < 85:
    print(f"ortalama: {round(ortalama, 2)} => 4")
elif 85 <= ortalama <= 100:
    print(f"ortalama: {round(ortalama, 2)} => 5")
else:
    print("geçersiz not girdiniz")
