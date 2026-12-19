"""Configuração compartilhada dos testes."""
import sys
from pathlib import Path

import pandas as pd
import pytest

API_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(API_DIR))

from config import GOLDEN_DATASET_PATH, MODEL_HASH_PATH, MODEL_PATH  # noqa: E402
from model import FEATURES, load_model  # noqa: E402


@pytest.fixture(scope="session")
def golden_dataset():
    """Conjunto de teste separado no notebook, nunca usado no treino do modelo."""
    data = pd.read_csv(GOLDEN_DATASET_PATH)
    return data[FEATURES], data["target"]


@pytest.fixture(scope="session")
def heart_model():
    """Modelo candidato à implantação, carregado com verificação de integridade."""
    return load_model(MODEL_PATH, MODEL_HASH_PATH)
