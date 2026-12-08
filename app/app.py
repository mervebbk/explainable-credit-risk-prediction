import os
import sys

import joblib
import streamlit as st

# src/ klasöründeki ortak kodu kullan (eğitim ve tahmin aynı özellikleri üretir)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from decision_support import MODEL_YOLU, karar_ver, meta_yukle  # noqa: E402
from features import kullanici_ozellikleri  # noqa: E402

st.set_page_config(page_title="Kredi Riski Tahmin Sistemi", page_icon="🏦", layout="wide")


@st.cache_resource
def yukle():
    return joblib.load(MODEL_YOLU), meta_yukle()


model, meta = yukle()
ESIK_ONAY = meta["esik_onay"]
ESIK_RED = meta["esik_red"]

st.title("Açıklanabilir Yapay Zekâ Tabanlı Kredi Riski Tahmini")
st.caption(
    "Akademik amaçlı karar destek prototipi. Model, Tayvan kredi kartı verisiyle (UCI, 2005) eğitilmiştir; "
    "gerçek bir kredi başvurusu kararı değildir."
)

st.header("Kredi Kartı Bilgileriniz")
sol, sag = st.columns(2)
with sol:
    kart_limiti = st.number_input("Toplam kart limiti (TL)", min_value=1000, value=50000, step=1000)
    ort_borc = st.number_input("Son 6 ayda ortalama aylık ekstre borcu (TL)", min_value=0, value=15000, step=500)
    ort_odeme = st.number_input("Son 6 ayda ortalama aylık ödediğiniz tutar (TL)", min_value=0, value=5000, step=500)
    yas = st.number_input("Yaş", min_value=18, max_value=79, value=30)
with sag:
    gecikme_sayisi = st.slider("Son 6 ayda kaç ay ödeme gecikti?", 0, 6, 0)
    en_uzun = st.slider("En uzun gecikme (ay)", 0, 8, 0)
    son_ay = st.slider("Son ayda gecikme (ay, 0 = gecikme yok)", 0, 8, 0)

en_uzun = max(en_uzun, son_ay)
if gecikme_sayisi == 0 and en_uzun > 0:
    st.warning("Gecikme ay sayısı 0 iken en uzun gecikme 0'dan büyük olamaz; gecikme ay sayısı 1 kabul edildi.")
    gecikme_sayisi = 1

if st.button("Riski Hesapla", type="primary"):
    girdi = kullanici_ozellikleri(kart_limiti, ort_borc, ort_odeme, gecikme_sayisi, en_uzun, son_ay, yas)
    risk = float(model.predict_proba(girdi)[0, 1])
    karar = karar_ver(risk, ESIK_ONAY, ESIK_RED)

    st.subheader("Tahmin Sonucu")
    st.metric("Temerrüt Risk Olasılığı", f"%{risk * 100:.1f}")
    if karar == "Onayla":
        st.success(f"Karar önerisi: {karar}")
    elif karar == "Manuel İnceleme":
        st.warning(f"Karar önerisi: {karar}")
    else:
        st.error(f"Karar önerisi: {karar}")

    st.caption(
        f"Karar bölgeleri: %{ESIK_ONAY * 100:.0f} altı Onayla, %{ESIK_ONAY * 100:.0f}-%{ESIK_RED * 100:.0f} "
        f"Manuel İnceleme, %{ESIK_RED * 100:.0f} ve üzeri Reddet."
    )
    with st.expander("Modele giren özellikler"):
        st.dataframe(girdi)
