"""Predição de um paciente com o pipeline carregado."""
import pandas as pd

# Mesma ordem de colunas usada no treino (ver notebook, seção 5.1).
FEATURES = [
    "age", "rest_bp", "chol", "max_hr", "oldpeak", "ca",
    "sex", "fbs", "ex_ang",
    "chest_pain", "rest_ecg", "slope", "thal",
]

LABELS = {0: "Sem doença cardíaca", 1: "Com doença cardíaca"}


def predict_patient(model, patient: dict) -> dict:
    """Devolve a classe prevista, o rótulo e a probabilidade de doença de um paciente."""
    features = pd.DataFrame([patient])[FEATURES]
    prediction = int(model.predict(features)[0])
    probability = float(model.predict_proba(features)[0][1])
    return {
        "prediction": prediction,
        "label": LABELS[prediction],
        "probability": round(probability, 4),
    }
