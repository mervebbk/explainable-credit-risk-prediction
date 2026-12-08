# Model Notları (v2: oransal özellikler)

Güncel model `python src/train.py` ile üretilir. Çıktılar: `models/kredi_risk_modeli_oransal.pkl`
ve `models/model_metadata.json` (özellikler, eşikler, test metrikleri). Uygulama (`app/app.py`)
eşikleri ve modeli yalnızca bu dosyalardan okur; eşikleri kodda elle yazmaya gerek yoktur.

## Neden yeniden eğitildi?

- Eski model (`03_model_egitimi.ipynb`) Tayvan doları cinsinden ham tutarlarla eğitilmişti; TL ile kullanılamaz.
- Uygulamadaki eşikler (0.20 / 0.40) ile notebook'ta seçilen eşik (0.15) birbiriyle uyumsuzdu.

## Özellikler (6 adet, `src/features.py`)

`limit_kullanim_orani`, `odeme_orani`, `gecikme_sayisi`, `en_uzun_gecikme`, `son_ay_gecikme`, `AGE`.
Oranlar para birimine bağımlı değildir. `SEX` kullanılmaz. Gelir bilgisi UCI verisinde yoktur; gelir
ve borç/gelir oranı banka kuralı katmanında (`data/external/banka_kriterleri.csv`) ele alınacaktır.

## Karşılaştırma (egitim verisinde 5 katlı çapraz doğrulama, kalibre RF)

| Özellik kümesi | ROC-AUC | Brier |
|---|---|---|
| 22 ham özellik (eski) | 0.7779 | 0.1358 |
| 5 oransal özellik | 0.7601 | 0.1413 |
| **6 oransal özellik (seçilen)** | 0.7687 | 0.1358 |

Para birimine bağımsızlığın bedeli yaklaşık 0.01 ROC-AUC'dir.

## Eşik seçimi (tek kaynak: model_metadata.json)

- Eşikler yalnızca **eğitim verisinin out-of-fold olasılıklarıyla** seçilir; test verisi yalnızca son değerlendirmede kullanılır.
- `esik_onay`: yanlış onay maliyeti 5, yanlış ret maliyeti 1 varsayımıyla toplam maliyeti en azaltan eşik (0.21).
- `esik_red = 0.50`: kalibre olasılık 0.5 ve üzeri, temerrüdün temerrütsüzlükten daha olası olduğu anlamına gelir.
- Bölgeler: **Onayla** (p < 0.21), **Manuel İnceleme** (0.21 - 0.50), **Reddet** (p ≥ 0.50).
  Riskli başvurular otomatik reddedilmez; yalnızca yüksek riskliler reddedilir, ara bölge insan incelemesine gider.
- Maliyet oranı (5:1) bir varsayımdır, gerçek bir bankanın maliyetini temsil etmez.

## Test sonuçları (6.000 müşteri, bir kez değerlendirildi)

ROC-AUC 0.7652, PR-AUC 0.5509, KS 0.4129, Gini 0.5305, Brier 0.138.

| Karar | Müşteri payı | Gerçek temerrüt oranı |
|---|---|---|
| Onayla | %67.0 | %11.9 |
| Manuel İnceleme | %19.8 | %28.3 |
| Reddet | %13.2 | %64.8 |

Bölgeler artan risk sırasındadır (genel temerrüt oranı %22.1).

## Eski dosyalar

`models/credit_risk_model.pkl` ve `models/preprocessor.pkl`, `03_model_egitimi.ipynb` çıktısıdır (22 ham
özellik, ROC-AUC 0.7758). Karşılaştırma için tutuluyor; uygulama artık kullanmıyor.
