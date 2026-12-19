"""Esquemas de entrada e saída da API, com validação de tipo e de faixa de cada atributo."""
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class PatientSchema(BaseModel):
    """Dados clínicos de um paciente. Não há campos de identificação (minimização de dados)."""

    model_config = ConfigDict(
        extra="forbid",
        json_schema_extra={
            "example": {
                "age": 62, "sex": 1, "chest_pain": "asymptomatic", "rest_bp": 145,
                "chol": 280, "fbs": 1, "rest_ecg": 2, "max_hr": 115, "ex_ang": 1,
                "oldpeak": 2.6, "slope": 2, "ca": 2, "thal": "reversable",
            }
        },
    )

    age: int = Field(ge=1, le=120, description="Idade em anos")
    sex: Literal[0, 1] = Field(description="Sexo: 1 = masculino, 0 = feminino")
    chest_pain: Literal["typical", "nontypical", "nonanginal", "asymptomatic"] = Field(
        description="Tipo de dor no peito"
    )
    rest_bp: int = Field(ge=50, le=250, description="Pressão arterial em repouso (mm Hg)")
    chol: int = Field(ge=80, le=700, description="Colesterol sérico (mg/dl)")
    fbs: Literal[0, 1] = Field(description="Glicemia em jejum > 120 mg/dl: 1 = sim, 0 = não")
    rest_ecg: Literal[0, 1, 2] = Field(
        description="ECG em repouso: 0 = normal, 1 = anormalidade ST-T, 2 = hipertrofia ventricular esquerda"
    )
    max_hr: int = Field(ge=50, le=250, description="Frequência cardíaca máxima no teste de esforço")
    ex_ang: Literal[0, 1] = Field(description="Angina induzida por exercício: 1 = sim, 0 = não")
    oldpeak: float = Field(ge=0, le=10, description="Depressão do segmento ST induzida pelo exercício")
    slope: Literal[1, 2, 3] = Field(
        description="Inclinação do segmento ST: 1 = ascendente, 2 = plana, 3 = descendente"
    )
    ca: int = Field(ge=0, le=3, description="Número de vasos principais coloridos na fluoroscopia (0 a 3)")
    thal: Literal["normal", "fixed", "reversable"] = Field(description="Resultado da cintilografia com tálio")


class PredictionSchema(BaseModel):
    """Resultado da predição."""

    prediction: int = Field(description="Classe prevista: 1 = com doença, 0 = sem doença")
    label: str = Field(description="Descrição da classe prevista")
    probability: float = Field(description="Probabilidade estimada de doença cardíaca (0 a 1)")


class HealthSchema(BaseModel):
    """Situação da API e do modelo carregado."""

    status: str
    model: str
