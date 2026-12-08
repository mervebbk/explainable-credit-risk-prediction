import os
from analiz import KOK, ONAY_ESIGI, adalet, tahmin, test_verisi, yukle

model, pre = yukle()
df = test_verisi()
tablo, ozet = adalet(df, tahmin(model, pre, df))
os.makedirs(os.path.join(KOK, "reports"), exist_ok=True)
metin = (f"# Adalet Analizi\n\nTest kümesi: {len(df)} kişi, eşik: {ONAY_ESIGI}. "
         "Özet tabloda 100 kişiden küçük gruplar dışarıda bırakılmıştır.\n")
for baslik, t in (("Özet", ozet), ("Gruplar", tablo)):
    t = t.round(3)
    satir = [list(t.columns), ["---"] * len(t.columns), *t.values.tolist()]
    metin += f"\n## {baslik}\n\n" + "".join("| " + " | ".join(map(str, r)) + " |\n" for r in satir)
open(os.path.join(KOK, "reports", "adalet_analizi.md"), "w", encoding="utf-8").write(metin)
print(metin)