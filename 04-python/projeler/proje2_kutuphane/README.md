# Proje 2 - Kütüphane Yönetim Sistemi

ZeroMQ ve PyQt5 ile yaptığım kütüphane uygulaması. Arayüzden kitap listeleme, arama, ekleme, ödünç alma ve iade yapılabiliyor. İstemci istekleri JSON olarak sunucuya gönderiyor, sunucu da ornek.json dosyasını güncelleyip cevap gönderiyor.

Gerekli kütüphaneler: pip3 install pyzmq PyQt5

Önce sunucuyu açmak gerekiyor: python3 sunucu.py
Sonra başka bir terminalde istemciyi açıyoruz: python3 istemci.py
