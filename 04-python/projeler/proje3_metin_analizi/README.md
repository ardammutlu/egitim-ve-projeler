# Proje 3 - Metin Analizi

Metindeki toplam kelime sayısını, en çok geçen kelimeyi, cümle sayısını ve ortalama kelime uzunluğunu buluyor. Sonra bir kelime arıyor, istenirse başka bir kelimeyle değiştiriyor. Sonuçlar ve süreler operation_report.txt dosyasına yazılıyor, değiştirilmiş metin de suanki_metin.txt dosyasına kaydediliyor.

Çalıştırmak için: python3 metin_analizi.py
Metin klavyeden yazılabilir ya da ornek_metin.txt gibi bir dosyadan okunabilir.

Kelimeleri boşluklardan ayırıp baştaki ve sondaki noktalama işaretlerini sildim. Cümleleri de nokta, ünlem ve soru işaretine göre saydım. Aramada sadece kelimenin tamamı sayılıyor, mesela "ev" ararken "evet" sayılmıyor.
