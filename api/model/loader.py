"""Carga do modelo embarcado, com verificação de integridade do arquivo."""
import hashlib
import pickle
from pathlib import Path


class ModelIntegrityError(Exception):
    """O arquivo do modelo não confere com o hash SHA-256 esperado."""


def file_sha256(path: Path) -> str:
    """Calcula o hash SHA-256 de um arquivo."""
    digest = hashlib.sha256()
    with open(path, "rb") as file:
        for chunk in iter(lambda: file.read(8192), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_model(model_path: Path, hash_path: Path):
    """Carrega o pipeline do modelo somente se o hash do arquivo conferir.

    Arquivos pickle podem executar código ao serem carregados. Por isso o
    arquivo é comparado com o SHA-256 gerado no notebook antes do pickle.load.
    """
    expected_hash = Path(hash_path).read_text(encoding="utf-8").split()[0].strip().lower()
    actual_hash = file_sha256(model_path)
    if actual_hash != expected_hash:
        raise ModelIntegrityError(
            f"Hash do modelo não confere (esperado {expected_hash}, obtido {actual_hash}). "
            "O arquivo pode ter sido alterado: o modelo não foi carregado."
        )
    with open(model_path, "rb") as file:
        return pickle.load(file)
