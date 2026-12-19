"""Teste de desempenho do modelo: barra a implantação de um modelo que não atenda aos requisitos.

Execute antes de substituir o arquivo do modelo:
    pytest -v tests/test_model_performance.py
"""
import pytest
from sklearn.dummy import DummyClassifier

from model import PERFORMANCE_REQUIREMENTS, evaluate_model, failed_requirements


@pytest.mark.parametrize("metric, minimum", PERFORMANCE_REQUIREMENTS.items())
def test_model_meets_performance_requirement(heart_model, golden_dataset, metric, minimum):
    """Cada métrica do modelo no golden dataset deve atingir o mínimo exigido."""
    features, target = golden_dataset
    metrics = evaluate_model(heart_model, features, target)
    assert metrics[metric] >= minimum, (
        f"{metric} = {metrics[metric]:.3f}, abaixo do mínimo de {minimum:.2f}: "
        "o modelo não deve ser implantado."
    )


def test_weak_model_is_rejected(golden_dataset):
    """Um modelo que sempre prevê a classe majoritária precisa ser reprovado pelos requisitos."""
    features, target = golden_dataset
    weak_model = DummyClassifier(strategy="most_frequent").fit(features, target)
    metrics = evaluate_model(weak_model, features, target)
    assert failed_requirements(metrics), "Os requisitos deveriam reprovar um modelo trivial."
