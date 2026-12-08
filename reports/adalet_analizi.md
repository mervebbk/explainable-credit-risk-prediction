# Adalet Analizi

Test kümesi: 6000 kişi, eşik: 0.15. Özet tabloda 100 kişiden küçük gruplar dışarıda bırakılmıştır.

## Özet

| Özellik | Onay oranı eşitsizliği (min/maks) | FPR farkı | TPR farkı |
| --- | --- | --- | --- |
| Cinsiyet | 0.967 | 0.011 | 0.008 |
| Eğitim | 0.79 | 0.138 | 0.066 |
| Medeni durum | 0.976 | 0.002 | 0.005 |
| Yaş | 0.866 | 0.076 | 0.07 |

## Gruplar

| Özellik | Grup | Kişi | Gerçek temerrüt | Onay oranı | Yanlış pozitif oranı | Yakalama (TPR) |
| --- | --- | --- | --- | --- | --- | --- |
| Cinsiyet | Erkek | 2402 | 0.234 | 0.531 | 0.381 | 0.758 |
| Cinsiyet | Kadın | 3598 | 0.213 | 0.549 | 0.37 | 0.749 |
| Yaş | <30 | 1912 | 0.223 | 0.505 | 0.409 | 0.792 |
| Yaş | 30-39 | 2198 | 0.206 | 0.584 | 0.333 | 0.737 |
| Yaş | 40-49 | 1341 | 0.233 | 0.535 | 0.387 | 0.721 |
| Yaş | 50+ | 549 | 0.246 | 0.515 | 0.396 | 0.756 |
| Eğitim | Diğer | 82 | 0.061 | 0.768 | 0.221 | 0.4 |
| Eğitim | Lisansüstü | 2130 | 0.19 | 0.621 | 0.299 | 0.723 |
| Eğitim | Lise | 1014 | 0.257 | 0.49 | 0.437 | 0.72 |
| Eğitim | Üniversite | 2774 | 0.236 | 0.493 | 0.42 | 0.787 |
| Medeni durum | Bekar | 3158 | 0.205 | 0.548 | 0.374 | 0.751 |
| Medeni durum | Diğer | 75 | 0.16 | 0.493 | 0.476 | 0.667 |
| Medeni durum | Evli | 2767 | 0.241 | 0.535 | 0.372 | 0.756 |