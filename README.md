# Enflasyon ve Yatırım Takip Sistemi

Python 3.11+ ile geliştirilmiş, yatırımlarınızın nominal ve reel getirilerini enflasyona göre hesaplayan kapsamlı bir yatırım takip yazılımı.

## 🎯 Özellikler

- ✅ **Yatırım Yönetimi**: Birden fazla hisse/fon yatırımını aynı anda takip edebilme
- ✅ **Aylık Veri Girişi**: Her ay için hisse/fon fiyatı ve enflasyon oranı girişi
- ✅ **Nominal Getiri Hesaplama**: Yatırımınızın nominal (görünen) getirisini hesaplama
- ✅ **Reel Getiri Hesaplama**: Enflasyona göre düzeltilmiş gerçek getiriyi hesaplama
- ✅ **Kümülatif Enflasyon**: Dönem boyunca biriken toplam enflasyonu görüntüleme
- ✅ **Aylık Detaylı Döküm**: Ay ay tüm verileri ve hesaplamaları görüntüleme
- ✅ **Veri Saklama**: Verilerinizi JSON formatında otomatik kaydetme ve yükleme
- ✅ **Kullanıcı Dostu Arayüz**: Terminal tabanlı, anlaşılır menü sistemi

## 📋 Gereksinimler

- Python 3.11 veya üzeri
- Standart Python kütüphaneleri (ek paket kurulumu gerekmez)

## 🚀 Kurulum

1. Dosyaları indirin:
```bash
git clone <repo-url>
cd deneme_3
```

2. Python sürümünüzü kontrol edin:
```bash
python3 --version
# Python 3.11.0 veya üzeri olmalı
```

3. Yazılımı çalıştırın:
```bash
python3 investment_calculator.py
```

## 📖 Kullanım

### Ana Menü

Programı çalıştırdığınızda aşağıdaki menü ile karşılaşacaksınız:

```
============================================================
              ENFLASYON VE YATIRIM TAKİP SİSTEMİ
============================================================

1. Yeni Yatırım Oluştur
2. Aylık Veri Ekle (Fiyat & Enflasyon)
3. Yatırım Özeti Görüntüle
4. Aylık Detaylı Döküm
5. Tüm Yatırımları Listele
0. Çıkış
```

### 1. Yeni Yatırım Oluşturma

Bir hisse veya fona yatırım yapmak için:

1. Ana menüden **1** seçin
2. Yatırım adını girin (örn: "THYAO", "XU100", "Fon A")
3. İlk yatırım tutarını TL olarak girin (örn: 10000)
4. İlk hisse/fon fiyatını girin (örn: 25.50)

Program otomatik olarak kaç pay/hisse aldığınızı hesaplayacaktır.

**Örnek:**
```
Yatırım adı: THYAO
İlk yatırım tutarı (TL): 10000
İlk hisse/fon fiyatı: 25.50

✓ Yatırım oluşturuldu!
  Yatırım: THYAO
  Tutar: 10,000.00 TL
  Fiyat: 25.50 TL
  Alınan Pay/Hisse: 392.1569
```

### 2. Aylık Veri Ekleme

Her ay için fiyat ve enflasyon verilerini girmek için:

1. Ana menüden **2** seçin
2. Listeden yatırımınızı seçin
3. Yıl ve ay bilgisini girin
4. O ayki hisse/fon fiyatını girin
5. O ayki enflasyon oranını (%) girin

**Örnek:**
```
Seçilen yatırım: THYAO
Yıl: 2024
Ay: 1
Hisse/fon fiyatı: 27.80
Aylık enflasyon oranı (%): 6.70

✓ Veri eklendi: 2024/01
```

### 3. Yatırım Özeti

Yatırımınızın genel performansını görmek için:

1. Ana menüden **3** seçin
2. Görüntülemek istediğiniz yatırımı seçin

**Örnek Çıktı:**
```
============================================================
YATIRIM: THYAO
============================================================

İlk Yatırım Bilgileri:
  Tutar: 10,000.00 TL
  İlk Fiyat: 25.5000 TL
  Alınan Pay/Hisse: 392.1569
  Veri Dönemi: 6 ay

Güncel Durum:
  Nominal Değer: 11,830.85 TL
  Reel Değer: 9,485.15 TL

Getiri:
  Nominal Getiri: 18.31%
  Reel Getiri: -5.15%
  Kümülatif Enflasyon: 24.73%
```

**Açıklama:**
- **Nominal Değer**: Günümüz parasıyla varlığınızın değeri
- **Reel Değer**: Enflasyon etkisi çıkarıldığında gerçek değer
- **Nominal Getiri**: Görünen getiri (%)
- **Reel Getiri**: Enflasyona göre düzeltilmiş gerçek getiri (%)
- **Kümülatif Enflasyon**: Dönem boyunca biriken toplam enflasyon

### 4. Aylık Detaylı Döküm

Ay ay tüm verileri ve hesaplamaları görmek için:

1. Ana menüden **4** seçin
2. Görüntülemek istediğiniz yatırımı seçin

**Örnek Çıktı:**
```
Ay         Fiyat    Enflasyon         Nominal            Reel   Kml.Enf
---------------------------------------------------------------------------
2024/01    27.80        6.70%      10,467.66       9,810.37     6.70%
2024/02    29.30        4.53%      10,796.02       9,679.62    11.53%
2024/03    30.50        3.16%      11,174.13       9,711.74    15.06%
...
```

### 5. Tüm Yatırımları Listeleme

Portförünüzdeki tüm yatırımları görmek için ana menüden **5** seçin.

## 💡 Örnek Senaryo

Örnek bir kullanım senaryosunu görmek için:

```bash
python3 example_usage.py
```

Bu dosya, 10,000 TL başlangıç sermayesi ile 6 aylık bir yatırım senaryosunu gösterir.

## 📊 Hesaplama Metodolojisi

### Nominal Getiri
```
Nominal Getiri (%) = ((Güncel Değer - Başlangıç Tutarı) / Başlangıç Tutarı) × 100
```

### Kümülatif Enflasyon
```
Kümülatif Enflasyon = (1 + e₁/100) × (1 + e₂/100) × ... × (1 + eₙ/100) - 1
```
Burada e₁, e₂, ..., eₙ her ayın enflasyon oranlarıdır.

### Reel Değer
```
Reel Değer = Nominal Değer / (1 + Kümülatif Enflasyon)
```

### Reel Getiri
```
Reel Getiri (%) = ((Reel Değer - Başlangıç Tutarı) / Başlangıç Tutarı) × 100
```

## 💾 Veri Saklama

- Tüm verileriniz `portfolio_data.json` dosyasında saklanır
- Program her işlem sonrası otomatik olarak kaydeder
- JSON formatı sayesinde kolayca yedeklenebilir ve taşınabilir

## 🎓 Kullanım İpuçları

1. **Düzenli Veri Girişi**: Her ay sonunda o ayın verilerini girin
2. **Enflasyon Kaynakları**: TÜİK'in resmi aylık enflasyon verilerini kullanın
3. **Fiyat Bilgileri**: Ayın son iş günü kapanış fiyatlarını kullanın
4. **Yedekleme**: `portfolio_data.json` dosyasını düzenli yedekleyin
5. **Çoklu Yatırım**: Farklı hisse/fonları ayrı ayrı ekleyip karşılaştırın

## 📝 Örnek Kullanım Senaryosu

### Senaryo: BİST100'e 6 Aylık Yatırım

```
Başlangıç: 10,000 TL ile 100.50 TL fiyattan
Alınan pay: 99.5025 adet

Aylık Veriler:
- Ocak 2024: Fiyat 105.20 TL, Enflasyon %6.70
- Şubat 2024: Fiyat 108.50 TL, Enflasyon %4.53
- Mart 2024: Fiyat 112.30 TL, Enflasyon %3.16
- Nisan 2024: Fiyat 110.80 TL, Enflasyon %3.18
- Mayıs 2024: Fiyat 115.40 TL, Enflasyon %3.37
- Haziran 2024: Fiyat 118.90 TL, Enflasyon %1.64

Sonuç:
✓ Nominal Getiri: +18.31%
✗ Reel Getiri: -5.15%
⚠ Kümülatif Enflasyon: %24.73

Yorum: Nominal olarak kazanç var gibi görünse de,
       enflasyon nedeniyle gerçek alım gücü azalmış.
```

## 🔧 Teknik Detaylar

- **Dil**: Python 3.11+
- **Arayüz**: Terminal (CLI)
- **Veri Formatı**: JSON
- **Encoding**: UTF-8 (Türkçe karakter desteği)
- **Bağımlılıklar**: Yalnızca Python standart kütüphaneleri

## 📂 Dosya Yapısı

```
deneme_3/
├── investment_calculator.py   # Ana program
├── example_usage.py           # Örnek kullanım senaryosu
├── requirements.txt           # Gereksinimler (boş)
├── README.md                  # Bu dosya
└── portfolio_data.json        # Verileriniz (otomatik oluşturulur)
```

## ⚠️ Önemli Notlar

1. Bu yazılım **eğitim ve kişisel kullanım** amaçlıdır
2. Yatırım tavsiyesi değildir
3. Geçmiş performans gelecekteki sonuçları garanti etmez
4. Verilerinizi düzenli yedekleyin
5. Enflasyon ve fiyat verilerinin doğruluğu sonuçları etkiler

## 🤝 Katkıda Bulunma

Öneriler ve iyileştirmeler için pull request gönderebilirsiniz.

## 📄 Lisans

Bu proje eğitim amaçlı geliştirilmiştir.

## 📞 İletişim

Sorularınız için issue açabilirsiniz.

---

**Başarılı yatırımlar! 📈**
