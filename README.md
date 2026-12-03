Türk Bayrağı (Turtle + Pygame)
Python'un turtle kütüphanesi ile çizilen Türk bayrağı ve arka planda İstiklal Marşı çalan basit bir uygulama.

Özellikler
Türk bayrağının doğru oranlarda çizilmesi (kırmızı zemin + beyaz hilal + yıldız)
İstiklal Marşı'nın arka planda çalınması (pygame)
Müziğin ayrı bir thread'de çalışması (turtle penceresi donmaz)
Temiz ve okunabilir kod yapısı
Gereksinimler
Python 3.7 veya üzeri
pygame kütüphanesi
Mars.mp3 dosyası (İstiklal Marşı) — script ile aynı klasörde olmalıdır
Kurulum
pip install pygame
Dosya Yapısı
turk-bayragi/
├── TurkBayragi.py     # Ana program
├── Mars.mp3           # İstiklal Marşı (aynı klasörde olmalı)
└── README.md          # Bu dosya
Çalıştırma
Mars.mp3 dosyasının script ile aynı klasörde olduğundan emin olun.
Terminalde şu komutu çalıştırın:
python TurkBayragi.py
Program açıldığında:

Kırmızı arka planlı bir pencere açılır
Beyaz hilal ve yıldız çizilir
İstiklal Marşı otomatik olarak çalmaya başlar
Kod Açıklaması
Fonksiyon	Görevi
renkKonum()	Kalemi kaldırır, konuma gider, rengi ayarlar ve doldurmayı başlatır
yildiz()	5 köşeli beyaz yıldızı çizer
hilal()	Daire çizerek hilal oluşturur
muzikCal()	Pygame ile müziği yükler ve çalar
Müzik, ana thread'i bloke etmemesi için threading ile ayrı bir thread'de çalıştırılır.

Notlar
Mars.mp3 dosyası bulunamazsa program hata verir. Dosyanın adının ve konumunun doğru olduğundan emin olun.
Turtle penceresini kapatmak için pencerenin çarpı butonuna tıklayın.
Müzik bitene kadar çalmaya devam eder (veya pencere kapanana kadar).
Geliştirme Fikirleri

Müzik dosyası yoksa uyarı mesajı gösterme

Bayrak animasyonu (yavaşça çizilme)

Farklı boyut seçenekleri

Bayrağı kaydetme (screenshot)

Ses seviyesi kontrolü
Katkıda Bulunma
Projeyi fork edin
Yeni bir branch oluşturun
Değişikliklerinizi yapın
Pull Request gönderin
Lisans
Bu proje eğitim amaçlıdır. Dilediğiniz gibi kullanabilir ve geliştirebilirsiniz.
