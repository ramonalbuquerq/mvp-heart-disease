"""Configurações da API: caminhos dos artefatos do modelo e origens permitidas no CORS."""
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "ml_model" / "heart_model.pkl"
MODEL_HASH_PATH = BASE_DIR / "ml_model" / "heart_model.pkl.sha256"
GOLDEN_DATASET_PATH = BASE_DIR / "tests" / "data" / "golden_dataset_heart.csv"

# Em desenvolvimento o front-end é aberto direto do disco, então qualquer origem é aceita.
# Em produção, defina CORS_ORIGINS com o domínio do front-end (ex.: "https://meu-front.com").
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "*")
