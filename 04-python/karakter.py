kursAdi = "BtkAkademi Python ile Programlama Dersleri çalışmaları"
website = "https://www.btkakademi.gov.tr/"

sonuc = ' Btk Akademi '.strip()

sonuc = kursAdi.lower()

sonuc = website.count('.')

sonuc = website.startswith('https')

sonuc = website.endswith('tr')

sonuc = kursAdi.isalpha()

sonuc = kursAdi.replace(' ', '-').replace('ç','c').replace('ı','i').replace('ş','s').lower()

sonuc = kursAdi.replace('Python','ReactJs')

sonuc = website.find('aaa')

sonuc = kursAdi.split()

print(sonuc)
