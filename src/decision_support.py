"""Karar destek kurallari. Esikler tek kaynaktan (models/model_metadata.json) okunur."""
import json
import os

KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
META_YOLU = os.path.join(KOK, "models", "model_metadata.json")
MODEL_YOLU = os.path.join(KOK, "models", "kredi_risk_modeli_oransal.pkl")


def meta_yukle(yol: str = META_YOLU) -> dict:
    with open(yol, encoding="utf-8") as f:
        return json.load(f)


def karar_ver(risk_olasiligi: float, esik_onay: float, esik_red: float) -> str:
    """Temerrut olasiligina gore karar: Onayla / Manuel İnceleme / Reddet."""
    if risk_olasiligi < esik_onay:
        return "Onayla"
    if risk_olasiligi < esik_red:
        return "Manuel İnceleme"
    return "Reddet"
