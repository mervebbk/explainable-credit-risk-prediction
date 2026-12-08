# Veri Kaynakları ve Lisanslar

## 1. Model eğitim verisi

| Alan | Bilgi |
|---|---|
| Ad | Default of Credit Card Clients |
| Kaynak | UCI Machine Learning Repository, veri seti no 350 |
| Bağlantı | https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients |
| DOI | https://doi.org/10.24432/C55S3H |
| Oluşturan | I-Cheng Yeh |
| Kapsam | Tayvan, Nisan-Eylül 2005 aylık ödeme kayıtları |
| Boyut | 30.000 kayıt, 23 açıklayıcı değişken, ikili hedef (bir sonraki ay temerrüt) |
| Lisans | CC BY 4.0 (atıf zorunlu) |

**Atıf:** Yeh, I. (2009). *Default of Credit Card Clients* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C55S3H

**Sınırlılık:** Veri Tayvan kredi kartı müşterilerine aittir ve 2005 dönemini kapsar. Türkiye'deki
bireysel kredi kararlarını doğrudan temsil etmez. Türkiye uyarlaması oransal özelliklerle
(limit kullanım oranı, ödeme oranı, gecikme sayısı) ve aşağıdaki kamuya açık kaynaklarla yapılmıştır.

## 2. Türkiye'ye özgü kamuya açık kaynaklar

| Kaynak | Kullanım | Durum |
|---|---|---|
| Findeks kredi notu bantları (1-1900) | `data/external/findeks_bantlari.csv` | Eklendi |
| TCMB EVDS faiz istatistikleri | Ortalama kredi faizi (API anahtarı gerekir) | Yapılacak, seri kodu doğrulanmalı |
| BDDK kararları (bddk.org.tr) | Yasal sınırlar (kart limiti / gelir vb.) | Yapılacak, resmi siteden teyit edilmeli |
| Banka kriterleri | `data/external/banka_kriterleri.csv` | Elle doldurulacak, her satıra kaynak URL ve tarih yazılacak |

## 3. Sentetik / örnek veri

`data/external/ornek_profiller.csv` içindeki kişiler **sentetiktir**, gerçek kişileri
temsil etmez. Uygulamanın Türkiye senaryolarında nasıl davrandığını göstermek içindir.

## 4. Ham veri kuralı

Ham veri değiştirilmez. İşlenmiş veriler `data/processed/` altına yazılır.
