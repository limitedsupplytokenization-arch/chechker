# 🚀 Airdrop Checker

Modern ve kullanıcı dostu bir airdrop uygunluk kontrolü web uygulaması.

## ✨ Özellikler

- **Modern Tasarım**: Responsive ve kullanıcı dostu arayüz
- **Hızlı Kontrol**: Anında email uygunluk kontrolü
- **Güvenli**: Email adresleri saklanmaz
- **Responsive**: Tüm cihazlarda mükemmel görünüm
- **Kolay Kullanım**: Tek tıkla kontrol

## 🛠️ Kurulum

1. **Dosyaları İndirin**
   ```bash
   git clone [repository-url]
   cd airdrop-checker
   ```

2. **Email Verilerini Hazırlayın**
   - `emails.txt` dosyasına uygun email adreslerini ekleyin
   - Her satıra bir email adresi yazın

3. **Email Verilerini Optimize Edin** (Opsiyonel)
   ```bash
   python email_processor.py
   ```

4. **Uygulamayı Başlatın**
   - `index.html` dosyasını tarayıcıda açın
   - Veya bir web sunucusu kullanın

## 📁 Dosya Yapısı

```
airdrop-checker/
├── index.html          # Ana HTML dosyası
├── style.css           # CSS stilleri
├── script.js           # JavaScript fonksiyonları
├── emails.txt          # Email verileri
├── email_processor.py  # Email işleme scripti
└── README.md           # Bu dosya
```

## 🔧 Kullanım

### Email Verilerini Ekleme

1. `emails.txt` dosyasını açın
2. Her satıra bir email adresi yazın:
   ```
   user1@gmail.com
   user2@yahoo.com
   user3@hotmail.com
   ```

### Email Verilerini Optimize Etme

Python scripti ile email verilerinizi temizleyebilirsiniz:

```bash
python email_processor.py
```

Bu script:
- Geçersiz email adreslerini filtreler
- Tekrarlanan email'leri kaldırır
- Email'leri normalize eder
- İstatistikleri gösterir

### Web Uygulamasını Kullanma

1. `index.html` dosyasını tarayıcıda açın
2. Email adresini girin
3. "Kontrol Et" butonuna tıklayın
4. Sonucu görün

## 🎨 Özelleştirme

### Renkleri Değiştirme

`style.css` dosyasında CSS değişkenlerini düzenleyin:

```css
:root {
    --primary-color: #667eea;
    --secondary-color: #764ba2;
    --success-color: #4ade80;
    --error-color: #f87171;
}
```

### Logo ve Başlık Değiştirme

`index.html` dosyasında header bölümünü düzenleyin:

```html
<div class="logo">
    <i class="fas fa-rocket"></i>
    <h1>Kendi Başlığınız</h1>
</div>
```

## 📱 Responsive Tasarım

Uygulama tüm cihazlarda mükemmel çalışır:
- 📱 Mobil telefonlar
- 📱 Tabletler
- 💻 Masaüstü bilgisayarlar
- 🖥️ Büyük ekranlar

## 🔒 Güvenlik

- Email adresleri sadece kontrol edilir, saklanmaz
- Tüm veriler tarayıcıda işlenir
- Harici sunucuya veri gönderilmez

## 🚀 Performans

- Hızlı yükleme süreleri
- Optimize edilmiş kod
- Minimal bağımlılık
- Cache-friendly tasarım

## 🐛 Sorun Giderme

### Email Dosyası Bulunamıyor
- `emails.txt` dosyasının mevcut olduğundan emin olun
- Dosya yolunu kontrol edin

### JavaScript Hataları
- Tarayıcı konsolunu kontrol edin
- Dosya yollarının doğru olduğundan emin olun

### Stil Sorunları
- CSS dosyasının yüklendiğinden emin olun
- Tarayıcı cache'ini temizleyin

## 📞 Destek

Sorunlarınız için:
1. GitHub Issues kullanın
2. Dokümantasyonu kontrol edin
3. Kod örneklerini inceleyin

## 📄 Lisans

Bu proje MIT lisansı altında lisanslanmıştır.

---

**Not**: Bu uygulama demo amaçlıdır. Gerçek airdrop projelerinde ek güvenlik önlemleri alınmalıdır.


