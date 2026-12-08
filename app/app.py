import os
import sys
import pandas as pd
import streamlit as st

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))
from analiz import (ONAY_ESIGI, PAY, RED_ESIGI, aciklama, adalet, oneriler,
                    tahmin, test_verisi, yukle)

st.set_page_config(page_title="Kredi Riski Karar Destek", page_icon="🏦", layout="wide")
st.title("Açıklanabilir Kredi Riski Karar Destek Sistemi")
model, pre = st.cache_resource(yukle)()
df = st.cache_data(test_verisi)()
olasilik = st.cache_data(lambda: tahmin(model, pre, df))()


def karar(p):
    return "Onayla" if p < ONAY_ESIGI else "Manuel İnceleme" if p < RED_ESIGI else "Reddet"


t1, t2, t3, t4 = st.tabs(["Tahmin ve açıklama", "Toplu tahmin", "Maliyet analizi", "Adalet analizi"])

with t1:
    c1, c2, c3 = st.columns(3)
    v = {"LIMIT_BAL": c1.number_input("Kredi limiti", 10000, 1000000, 100000, 10000),
         "AGE": c2.number_input("Yaş", 21, 79, 35),
         "EDUCATION": c3.selectbox("Eğitim", [1, 2, 3, 4], format_func=lambda x: {1: "Lisansüstü", 2: "Üniversite", 3: "Lise", 4: "Diğer"}[x]),
         "MARRIAGE": c1.selectbox("Medeni durum", [1, 2, 3], format_func=lambda x: {1: "Evli", 2: "Bekar", 3: "Diğer"}[x])}
    with st.expander("Ödeme geçmişi ve tutarlar (1 = en yakın ay)", expanded=True):
        c1, c2, c3 = st.columns(3)
        for i, ad in enumerate(PAY, 1):
            v[ad] = c1.selectbox(f"{i}. ay ödeme durumu", list(range(-2, 9)), index=2)
            v[f"BILL_AMT{i}"] = c2.number_input(f"{i}. ay fatura", value=5000, step=1000)
            v[f"PAY_AMT{i}"] = c3.number_input(f"{i}. ay ödenen", min_value=0, value=2000, step=500)
    musteri = pd.DataFrame([v])
    p = tahmin(model, pre, musteri)[0]
    st.metric("Temerrüt riski", f"%{p * 100:.1f}")
    st.info(f"Karar önerisi: {karar(p)}")
    st.subheader("Bu sonucu ne etkiledi?")
    st.caption("Pozitif değer: bu bilgi, tipik müşteriye göre riski artırıyor.")
    etki = aciklama(model, pre, musteri, df).head(8)
    st.bar_chart(etki)
    st.subheader("Ne farklı olsaydı?")
    st.dataframe(oneriler(model, pre, musteri), hide_index=True)
    rapor = (f"Temerrüt riski: %{p * 100:.1f}\nKarar: {karar(p)}\n\n"
             f"Başlıca etkenler:\n{etki.round(3).to_string()}\n")
    st.download_button("Karar raporunu indir", rapor, "karar_raporu.txt")

with t2:
    dosya = st.file_uploader("Müşteri CSV dosyası", type="csv")
    if dosya:
        toplu = pd.read_csv(dosya)
        eksik = set(pre.feature_names_in_) - set(toplu.columns)
        if eksik:
            st.error(f"Eksik sütunlar: {', '.join(sorted(eksik))}")
        else:
            toplu["Risk"] = tahmin(model, pre, toplu)
            toplu["Karar"] = toplu["Risk"].map(karar)
            st.dataframe(toplu)
            st.download_button("Sonuçları indir", toplu.to_csv(index=False), "sonuclar.csv")

with t3:
    oran = st.slider("Kaçırılan temerrüt, yanlış redden kaç kat pahalı?", 1, 10, 5)
    y = df["default.payment.next.month"].to_numpy()
    maliyet = pd.Series({e / 100: oran * ((olasilik < e / 100) & (y == 1)).sum()
                         + ((olasilik >= e / 100) & (y == 0)).sum() for e in range(5, 81)})
    st.line_chart(maliyet)
    st.write(f"En düşük maliyetli eşik: **{maliyet.idxmin():.2f}**")
    st.caption("Test verisi üzerinde keşif amaçlıdır; nihai eşik doğrulama verisinde seçilmelidir.")

with t4:
    esik = st.slider("Karar eşiği", 0.05, 0.80, ONAY_ESIGI, 0.01)
    tablo, ozet = adalet(df, olasilik, esik)
    st.dataframe(ozet, hide_index=True)
    st.dataframe(tablo, hide_index=True)
    st.caption("Cinsiyet modele girdi değildir; yaş, eğitim ve medeni durum girdidir.")