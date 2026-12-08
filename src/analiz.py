"""Adalet analizi, yerel açıklama ve karşı-olgusal öneriler."""
import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split

KOK = os.path.join(os.path.dirname(__file__), "..")
ONAY_ESIGI, RED_ESIGI = 0.15, 0.40
PAY = ["PAY_0", "PAY_2", "PAY_3", "PAY_4", "PAY_5", "PAY_6"]


def _bul(*adaylar):
    for a in adaylar:
        yol = os.path.join(KOK, a)
        if os.path.exists(yol):
            return yol
    raise FileNotFoundError(f"Dosya bulunamadı: {adaylar}")


def yukle():
    return tuple(joblib.load(_bul(f"models/{ad}", f"reports/models/{ad}"))
                 for ad in ("credit_risk_model.pkl", "preprocessor.pkl"))


def tahmin(model, pre, X):
    return model.predict_proba(pre.transform(X[list(pre.feature_names_in_)]))[:, 1]


def test_verisi():
    """Not defterindeki ile aynı test bölünmesi."""
    df = pd.read_csv(_bul("data/raw/UCI_Credit_Card.csv", "data/UCI_Credit_Card.csv"))
    return train_test_split(df, test_size=0.20, random_state=42,
                            stratify=df["default.payment.next.month"])[1]


def adalet(df, olasilik, esik=ONAY_ESIGI):
    """Riskli = otomatik onaylanmayan (olasılık >= eşik)."""
    d = df.assign(risk=olasilik >= esik, y=df["default.payment.next.month"])
    gruplar = {
        "Cinsiyet": d["SEX"].map({1: "Erkek", 2: "Kadın"}),
        "Yaş": pd.cut(d["AGE"], [0, 29, 39, 49, 200],
                      labels=["<30", "30-39", "40-49", "50+"]),
        "Eğitim": d["EDUCATION"].map({1: "Lisansüstü", 2: "Üniversite", 3: "Lise"}).fillna("Diğer"),
        "Medeni durum": d["MARRIAGE"].map({1: "Evli", 2: "Bekar"}).fillna("Diğer"),
    }
    satirlar = []
    for ozellik, g in gruplar.items():
        for ad, x in d.groupby(g, observed=True):
            satirlar.append({
                "Özellik": ozellik, "Grup": str(ad), "Kişi": len(x),
                "Gerçek temerrüt": x.y.mean(), "Onay oranı": 1 - x.risk.mean(),
                "Yanlış pozitif oranı": x.risk[x.y == 0].mean(),
                "Yakalama (TPR)": x.risk[x.y == 1].mean()})
    tablo = pd.DataFrame(satirlar)
    ozet = []
    for ozellik, t in tablo.groupby("Özellik"):
        t = t[t["Kişi"] >= 100]  # küçük gruplar yanıltıcı olur
        ozet.append({
            "Özellik": ozellik,
            "Onay oranı eşitsizliği (min/maks)": t["Onay oranı"].min() / t["Onay oranı"].max(),
            "FPR farkı": t["Yanlış pozitif oranı"].max() - t["Yanlış pozitif oranı"].min(),
            "TPR farkı": t["Yakalama (TPR)"].max() - t["Yakalama (TPR)"].min()})
    return tablo, pd.DataFrame(ozet)


def aciklama(model, pre, musteri, referans):
    """Her değeri tipik (medyan) müşterininkiyle değiştirip risk farkını ölçer."""
    cols = list(pre.feature_names_in_)
    X = pd.concat([musteri[cols]] * (len(cols) + 1), ignore_index=True)
    for i, c in enumerate(cols, 1):
        X.loc[i, c] = int(referans[c].median())
    p = tahmin(model, pre, X)
    s = pd.Series(p[0] - p[1:], index=cols, name="Riske etkisi")
    return s.sort_values(key=abs, ascending=False)


def oneriler(model, pre, musteri):
    """Karşı-olgusal senaryolar (nedensellik iddiası taşımaz)."""
    once = tahmin(model, pre, musteri)[0]
    s = {}
    x = musteri.copy(); x[PAY] = x[PAY].clip(upper=0); s["Gecikme hiç olmasaydı"] = x
    for k in (1.5, 2):
        x = musteri.copy()
        for i in range(1, 7):
            x[f"PAY_AMT{i}"] = x[f"PAY_AMT{i}"] * k
        s[f"Ödemeler {k} katı olsaydı"] = x
    x = musteri.copy()
    for i in range(1, 7):
        x[f"BILL_AMT{i}"] = x[f"BILL_AMT{i}"] * 0.5
    s["Fatura tutarları yarı olsaydı"] = x
    return pd.DataFrame([{"Senaryo": ad, "Yeni risk": r, "Değişim": r - once}
                         for ad, x in s.items() for r in [tahmin(model, pre, x)[0]]])