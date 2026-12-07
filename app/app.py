import streamlit as st
import pandas as pd
import joblib
import os
# Model dosyalarının yolları
MODEL_YOLU = os.path.join(
    os.path.dirname(__file__),
    "..",
    "models",
    "credit_risk_model.pkl"
)

PREPROCESSOR_YOLU = os.path.join(
    os.path.dirname(__file__),
    "..",
    "models",
    "preprocessor.pkl"
)
MODEL_YOLU = os.path.join(
    os.path.dirname(__file__),
    "..",
    "models",
    "credit_risk_model.pkl"
)

PREPROCESSOR_YOLU = os.path.join(
    os.path.dirname(__file__),
    "..",
    "models",
    "preprocessor.pkl"
)
# Model ve ön işleme nesnesini yükleme

model = joblib.load(MODEL_YOLU)
preprocessor = joblib.load(PREPROCESSOR_YOLU)

st.success("Model başarıyla yüklendi!")

st.header("Müşteri Bilgileri")

limit_bal = st.number_input(
    "Kredi Limiti",
    min_value=10000,
    max_value=1000000,
    value=100000,
    step=10000
)

age = st.number_input(
    "Yaş",
    min_value=21,
    max_value=79,
    value=35
)

education = st.selectbox(
    "Eğitim Durumu",
    [0, 1, 2, 3, 4, 5, 6]
)

marriage = st.selectbox(
    "Medeni Durum",
    [0, 1, 2, 3]
)

st.write("Temel müşteri bilgileri giriş alanları hazır.")

st.header("Ödeme Geçmişi")

pay_0 = st.selectbox("Son ödeme durumu", [-2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8])
pay_2 = st.selectbox("2 ay önceki ödeme durumu", [-2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8])
pay_3 = st.selectbox("3 ay önceki ödeme durumu", [-2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8])
pay_4 = st.selectbox("4 ay önceki ödeme durumu", [-2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8])
pay_5 = st.selectbox("5 ay önceki ödeme durumu", [-2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8])
pay_6 = st.selectbox("6 ay önceki ödeme durumu", [-2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8])

st.write("Ödeme geçmişi alanları hazır.")
st.header("Fatura ve Ödeme Tutarları")

bill_values = {}

for i in range(1, 7):
    bill_values[f"BILL_AMT{i}"] = st.number_input(
        f"{i}. ay fatura tutarı",
        value=5000,
        step=1000,
        key=f"bill_{i}"
    )

pay_values = {}

for i in range(1, 7):
    pay_values[f"PAY_AMT{i}"] = st.number_input(
        f"{i}. ay ödenen tutar",
        min_value=0,
        value=2000,
        step=500,
        key=f"payment_{i}"
    )

st.write("Fatura ve ödeme tutarları alanları hazır.")

st.header("Kredi Riski Tahmini")

if st.button("Tahmin İçin Verileri Hazırla"):

    musteri_verisi = pd.DataFrame([{
        "LIMIT_BAL": limit_bal,
        "EDUCATION": education,
        "MARRIAGE": marriage,
        "AGE": age,
        "PAY_0": pay_0,
        "PAY_2": pay_2,
        "PAY_3": pay_3,
        "PAY_4": pay_4,
        "PAY_5": pay_5,
        "PAY_6": pay_6,
        **bill_values,
        **pay_values
    }])

    st.success("Müşteri bilgileri başarıyla hazırlandı!")

    st.dataframe(musteri_verisi)
        # Veriyi model için dönüştürme
    musteri_islenmis = preprocessor.transform(musteri_verisi)

    # Temerrüt risk tahmini
    risk_olasiligi = model.predict_proba(musteri_islenmis)[0][1]

    st.subheader("Tahmin Sonucu")

    st.metric(
        "Temerrüt Risk Skoru",
        f"%{risk_olasiligi * 100:.2f}"
    )
        # Karar destek mekanizması
    if risk_olasiligi < 0.20:
        karar = "Onayla"
        st.success(f"Kredi Kararı: {karar}")

    elif risk_olasiligi < 0.40:
        karar = "Manuel İnceleme"
        st.warning(f"Kredi Kararı: {karar}")

    else:
        karar = "Reddet"
        st.error(f"Kredi Kararı: {karar}")