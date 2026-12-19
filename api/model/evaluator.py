"""Métricas de desempenho e requisitos mínimos que um modelo precisa atingir para ser implantado."""
from sklearn.metrics import accuracy_score, f1_score, recall_score, roc_auc_score

# Requisitos de desempenho, medidos no golden dataset (conjunto de teste separado no notebook).
# - Acurácia: a literatura com a base Cleveland relata cerca de 80%-85%; abaixo de 80% o modelo
#   não agrega em relação ao que já se obtém com modelos simples.
# - Recall: em triagem, deixar de identificar um doente é o erro mais grave, então exigimos
#   que pelo menos 80% dos doentes sejam identificados.
# - F1: impede que o recall seja "comprado" com excesso de falsos positivos.
# - ROC AUC: garante boa separação entre as classes, independentemente do limiar de decisão.
PERFORMANCE_REQUIREMENTS = {
    "accuracy": 0.80,
    "recall": 0.80,
    "f1": 0.80,
    "roc_auc": 0.85,
}


def evaluate_model(model, features, target) -> dict:
    """Calcula as métricas usadas nos requisitos de desempenho."""
    predictions = model.predict(features)
    probabilities = model.predict_proba(features)[:, 1]
    return {
        "accuracy": accuracy_score(target, predictions),
        "recall": recall_score(target, predictions, zero_division=0),
        "f1": f1_score(target, predictions, zero_division=0),
        "roc_auc": roc_auc_score(target, probabilities),
    }


def failed_requirements(metrics: dict, requirements: dict = PERFORMANCE_REQUIREMENTS) -> dict:
    """Devolve as métricas abaixo do mínimo exigido, no formato {métrica: (obtido, mínimo)}."""
    return {
        name: (metrics[name], minimum)
        for name, minimum in requirements.items()
        if metrics[name] < minimum
    }
