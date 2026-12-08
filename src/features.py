"""UCI kredi karti verisinden para birimine bagimsiz (oransal) ozellikler uretir.

Tutarlar Tayvan dolari cinsindendir. Oranlar TL icin de ayni anlami tasidigi icin
modelin Turkiye'ye uyarlanmasinda tutarlar yerine bu ozellikler kullanilir.
"""
import numpy as np
import pandas as pd

PAY_COLS = ["PAY_0", "PAY_2", "PAY_3", "PAY_4", "PAY_5", "PAY_6"]
BILL_COLS = [f"BILL_AMT{i}" for i in range(1, 7)]
PAYAMT_COLS = [f"PAY_AMT{i}" for i in range(1, 7)]


def oransal_ozellikler(df: pd.DataFrame) -> pd.DataFrame:
    """Ham UCI sutunlarindan oransal ozellikler hesaplar."""
    out = pd.DataFrame(index=df.index)
    limit = df["LIMIT_BAL"].replace(0, np.nan)

    out["limit_kullanim_orani"] = (df[BILL_COLS].mean(axis=1) / limit).clip(0, 2)
    toplam_fatura = df[BILL_COLS].clip(lower=0).sum(axis=1).replace(0, np.nan)
    out["odeme_orani"] = (df[PAYAMT_COLS].sum(axis=1) / toplam_fatura).fillna(1).clip(0, 1)
    out["gecikme_sayisi"] = (df[PAY_COLS] > 0).sum(axis=1)
    out["en_uzun_gecikme"] = df[PAY_COLS].clip(lower=0).max(axis=1)
    out["AGE"] = df["AGE"]
    return out.fillna(0)
