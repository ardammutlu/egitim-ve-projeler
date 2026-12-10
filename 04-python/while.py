baslangic = int(input("başlangıç: "))
bitis = int(input("bitiş: "))

i = baslangic
while i <= bitis:
    if i % 2 == 0:
        print(i)
    i += 1

i = 100
while i >= 1:
    print(i)
    i -= 1

sayilar = []
i = 0
while i < 5:
    sayi = int(input(f"{i + 1}. sayı: "))
    sayilar.append(sayi)
    i += 1

sayilar.sort()
print(sayilar)

username = input("username: ")
while username == "" or " " in username:
    username = input("username boşluk içeremez, tekrar girin: ")

print(f"hoş geldin {username}")
