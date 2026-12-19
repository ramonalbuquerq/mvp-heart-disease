"""Testes da rota de predição: resposta válida e rejeição de entradas inválidas."""
import pytest

from app import app

VALID_PATIENT = {
    "age": 62, "sex": 1, "chest_pain": "asymptomatic", "rest_bp": 145, "chol": 280,
    "fbs": 1, "rest_ecg": 2, "max_hr": 115, "ex_ang": 1, "oldpeak": 2.6,
    "slope": 2, "ca": 2, "thal": "reversable",
}


@pytest.fixture()
def client():
    return app.test_client()


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_predict_returns_class_and_probability(client):
    response = client.post("/predict", json=VALID_PATIENT)
    body = response.get_json()
    assert response.status_code == 200
    assert body["prediction"] in (0, 1)
    assert 0.0 <= body["probability"] <= 1.0


@pytest.mark.parametrize("field, invalid_value", [
    ("age", 300),
    ("chol", -10),
    ("chest_pain", "'; DROP TABLE pacientes; --"),
    ("thal", "unknown"),
])
def test_predict_rejects_invalid_values(client, field, invalid_value):
    response = client.post("/predict", json={**VALID_PATIENT, field: invalid_value})
    assert response.status_code == 422


def test_predict_rejects_extra_fields(client):
    """Campos de identificação (ex.: CPF) não são aceitos: a API recebe só o necessário."""
    response = client.post("/predict", json={**VALID_PATIENT, "cpf": "123.456.789-00"})
    assert response.status_code == 422
