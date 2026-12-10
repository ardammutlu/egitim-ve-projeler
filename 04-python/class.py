class BankaHesabi:
    def __init__(self, hesapSahibi):
        self.hesapSahibi = hesapSahibi
        self.bakiye = 0.0

    def paraYatir(self, miktar):
        self.bakiye += miktar
        return self.bakiye

    def paraCek(self, miktar):
        self.bakiye -= miktar
        return self.bakiye


hesap = BankaHesabi("Arda Mutluşahinoğlu")

print(hesap.hesapSahibi)
print(hesap.bakiye)
print(hesap.paraYatir(1000))
print(hesap.paraCek(500))
