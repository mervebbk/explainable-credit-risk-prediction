# Açıklanabilir Yapay Zekâ Tabanlı Kredi Riski Tahmini ve Karar Destek Sistemi

## Proje Hakkında

Bu proje, makine öğrenmesi ve açıklanabilir yapay zekâ (Explainable Artificial Intelligence - XAI) yöntemlerini kullanarak kredi riskini tahmin eden ve model kararlarını açıklayan bir karar destek sistemi geliştirmeyi amaçlamaktadır.

Geliştirilen sistem, kredi başvurusunda bulunan kişilerin kredi geri ödeme durumlarına ilişkin risk olasılıklarını tahmin edecek ve bu tahminlerin hangi faktörlerden etkilendiğini açıklayacaktır.

Bunun yanı sıra tahmin edilen risk olasılıkları, belirlenen risk eşikleri ve maliyet analizleri doğrultusunda karar destek mekanizmasına aktarılacaktır.

Projenin temel amacı, kredi risk değerlendirme süreçlerinde tahmin başarısının yanı sıra şeffaflık, yorumlanabilirlik ve güvenilirliği de sağlamaktır.

## Projenin Amaçları

- Kredi geri ödememe riskini tahmin edebilen makine öğrenmesi modelleri geliştirmek.
- Yorumlanabilir ve gelişmiş makine öğrenmesi algoritmalarını karşılaştırmak.
- Modellerin performansını uygun değerlendirme metrikleriyle analiz etmek.
- SHAP ve LIME yöntemleriyle model tahminlerini açıklamak.
- Bireysel kredi başvurularında risk tahminini etkileyen temel faktörleri belirlemek.
- Maliyet duyarlı bir karar destek mekanizması oluşturmak.
- Geliştirilen sistemi kullanıcı dostu bir arayüz üzerinden sunmak.

## Kullanılacak Yöntemler

### 1. Veri Seti ve Keşifsel Veri Analizi

- Açık kaynaklı kredi risk veri setlerinin incelenmesi.
- Veri setinin yapısının ve değişkenlerinin analiz edilmesi.
- Eksik ve aykırı değerlerin incelenmesi.
- Keşifsel veri analizi (EDA) gerçekleştirilmesi.
- Verilerin makine öğrenmesi modellerine uygun şekilde hazırlanması.

### 2. Makine Öğrenmesi Modelleri

Üç algoritma 5 katlı çapraz doğrulama ile karşılaştırılmıştır (`reports/model_karsilastirma.md`):

- Lojistik Regresyon
- Random Forest
- XGBoost

Farklar küçüktür (ROC-AUC 0.752 / 0.769 / 0.770). Uygulamada **sigmoid ile kalibre edilmiş Random Forest** kullanılır
(6 oransal özellik, `python src/train.py`); gerekçe ve karşılaştırmalar `docs/model_notlari.md` içindedir.

Modeller aşağıdaki performans metrikleri üzerinden değerlendirilecektir:

- ROC-AUC
- PR-AUC
- KS İstatistiği
- Gini Katsayısı
- Precision ve Recall
- Karışıklık Matrisi
- Brier Skoru

### 3. Açıklanabilir Yapay Zekâ (XAI)

Model tahminlerinin anlaşılabilir ve yorumlanabilir olmasını sağlamak amacıyla aşağıdaki yöntemler kullanılır veya planlanır:

- SHAP (SHapley Additive exPlanations): yerel açıklama, uygulamada mevcut
- LIME (Local Interpretable Model-agnostic Explanations): yerel açıklama, uygulamada mevcut
- Medyan referanslı özellik etkisi ve sabit "ne farklı olsaydı?" senaryoları (hiç gecikme olmasaydı, borç ödenseydi, limit kullanımı yarıya inseydi): mevcut
- Global özellik önem analizi (SHAP özet grafiği): **planlanıyor**
- Kısıtlı (gerçekçi/uygulanabilir) karşı-olgusal açıklama araması: **planlanıyor**; şu an yalnızca sabit senaryolar vardır

### 4. Karar Destek Sistemi

Model tarafından hesaplanan risk olasılıkları, belirlenen eşik değerleri (0.21 / 0.50) ve maliyet analizi doğrultusunda üç farklı karar kategorisine dönüştürülür:

- **Onay:** Düşük riskli başvurular.
- **Manuel İnceleme:** Orta seviyede risk taşıyan başvurular.
- **Red:** Yüksek riskli başvurular.

Sistem, verilen kararların arkasındaki temel faktörleri de kullanıcıya açıklar.

### 5. Uygulama Geliştirme

Sistem, Streamlit ile geliştirilmiş bir web arayüzü sunar (`streamlit run app/app.py`). Uygulamadaki özellikler:

- Kredi kartı ve kredi talebi bilgi formu (örnek sentetik profillerle)
- Kredi geri ödememe (temerrüt) risk olasılığı ve karar önerisi
- Bireysel tahmin açıklamaları (SHAP, LIME, medyan referanslı etki)
- Sabit senaryolarla "ne farklı olsaydı?" analizi
- Banka ön uygunluk ve maliyet karşılaştırması (onay tahmini değildir)
- Toplu tahmin (CSV), maliyet analizi, adalet analizi, Türkiye bağlam görünümü
- İsteğe bağlı: hedef popülasyon temerrüt oranı senaryosu (taban oranı düzeltmesi)

## Kullanılacak Teknolojiler

| Kategori | Teknolojiler |
|---|---|
| Programlama Dili | Python |
| Veri İşleme | Pandas, NumPy |
| Makine Öğrenmesi | Scikit-learn, XGBoost |
| Açıklanabilir Yapay Zekâ | SHAP, LIME |
| Veri Görselleştirme | Matplotlib, Streamlit grafikleri |
| Uygulama Geliştirme | Streamlit |
| Model Kaydetme | Joblib |
| Versiyon Kontrolü | Git, GitHub |

## Proje Klasör Yapısı

```text
app/  src/  tests/  data/  models/  notebooks/  reports/  docs/
```

## Veri Seti

UCI Default of Credit Card Clients (Tayvan, 2005; CC BY 4.0). Türkiye verisi yalnızca bağlam ve banka kuralları için kullanılır.

Test sonuçları (6.000 kişi, bir kez değerlendirildi): ROC-AUC 0.7652, PR-AUC 0.5509, KS 0.4129, Gini 0.5305, Brier 0.138.

**Önemli sınırlılık:** Model Tayvan'daki *kredi kartı* temerrüdünü öğrenmiştir; banka modülü ise Türkiye'de *ihtiyaç kredisi*
ön uygunluğunu gösterir. Olasılıklar %22,1'lik eğitim taban oranına bağlıdır. Ayrıntı: `docs/model_notlari.md`.

## Kurulum

Projenin yerel bilgisayarda çalıştırılması için aşağıdaki adımlar izlenebilir.

### 1. Repository'yi klonlama

```bash
git clone <depo-adresi>
```

### 2. Proje dizinine geçme

```bash
cd explainable-credit-risk-prediction-main
```

### 3. Sanal ortam oluşturma

```bash
python -m venv venv
```

### 4. Sanal ortamı etkinleştirme

Windows:

```bash
venv\Scripts\activate
```

macOS / Linux:

```bash
source venv/bin/activate
```

### 5. Gerekli kütüphaneleri yükleme

```bash
pip install -r requirements.txt
```

## Proje Geliştirme Durumu

- [x] GitHub repository oluşturulması
- [x] Python çalışma ortamının hazırlanması
- [x] Veri setinin seçilmesi ve temin edilmesi (`docs/veri_kaynaklari.md`)
- [x] Keşifsel veri analizi (`notebooks/01_veri_kesifsel_analiz.ipynb`)
- [x] Veri ön işleme (`notebooks/02_veri_on_isleme.ipynb`, `src/features.py`)
- [x] Makine öğrenmesi modellerinin geliştirilmesi (`src/train.py`, `src/model_karsilastirma.py`)
- [x] Model performanslarının değerlendirilmesi
- [x] SHAP ve LIME analizleri (`src/xai.py`)
- [x] Maliyet duyarlı karar destek sisteminin oluşturulması (`src/decision_support.py`)
- [x] Adillik analizi (`reports/adalet_analizi.md`)
- [x] Ek özellik ablasyonu (`src/ozellik_deneyi.py`, `reports/ozellik_deneyi.md`)
- [x] Streamlit uygulamasının geliştirilmesi
- [ ] Kısıtlı karşı-olgusal açıklama araması (şu an yalnızca sabit senaryolar)
- [ ] Global SHAP özet grafiği ve model karşılaştırmasında güven aralıkları
- [ ] Dış doğrulama (ikinci veri seti) ve kalibrasyon analizi
- [ ] Final raporu ve sunumun hazırlanması

## Etik İlkeler ve Sınırlılıklar

Kredi risk tahmini, bireylerin finansal durumlarını etkileyebilecek önemli bir uygulama alanıdır. Bu nedenle model şeffaflığı, adillik ve sorumlu yapay zekâ kullanımı proje kapsamında dikkate alınacaktır.

Proje akademik ve eğitim amaçlı geliştirilmektedir. Oluşturulacak tahminler ve karar önerileri gerçek kredi değerlendirme süreçlerinde doğrudan kullanılmak üzere tasarlanmamıştır.

Veri setlerinden kaynaklanabilecek yanlılıklar, model sınırlılıkları ve adillik konuları ayrıca değerlendirilecektir.

## Proje Ekibi

- Merve Başıbüyük
- Meryem Başıbüyük



## Uygulamayı Çalıştırma

```bash
python src/train.py              # modeli eğitir, models/ altına yazar
streamlit run app/app.py         # uygulamayı başlatır
python src/adalet_analizi.py     # reports/adalet_analizi.md üretir
python -m unittest discover -s tests
```
