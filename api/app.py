"""API Flask que serve, de forma embarcada, o modelo de predição de doença cardíaca."""
import logging
import mimetypes

from flask import redirect
from flask_cors import CORS
from flask_openapi3 import Info, OpenAPI, Tag

from config import CORS_ORIGINS, MODEL_HASH_PATH, MODEL_PATH
from model import load_model, predict_patient
from schemas import HealthSchema, PatientSchema, PredictionSchema

# No Windows, o registro pode associar .js e .css a "text/plain", e o navegador
# deixa de aplicar os arquivos do Swagger (a página fica em branco).
mimetypes.add_type("application/javascript", ".js")
mimetypes.add_type("text/css", ".css")

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

info = Info(title="API de Predição de Doença Cardíaca", version="1.0.0")
app = OpenAPI(__name__, info=info)
CORS(app, origins=CORS_ORIGINS)

home_tag = Tag(name="Documentação", description="Documentação da API (Swagger)")
predict_tag = Tag(name="Predição", description="Classificação de doença cardíaca a partir de dados clínicos")

# O modelo é carregado uma única vez, na subida da aplicação (modelo embarcado no back-end).
heart_model = load_model(MODEL_PATH, MODEL_HASH_PATH)
logger.info("Modelo carregado de %s", MODEL_PATH.name)


@app.get("/", tags=[home_tag])
def home():
    """Redireciona para a documentação Swagger da API."""
    return redirect("/openapi/swagger")


@app.get("/health", tags=[predict_tag], responses={200: HealthSchema})
def health():
    """Informa se a API está no ar e qual algoritmo está carregado."""
    model_name = type(heart_model.named_steps["model"]).__name__
    return {"status": "ok", "model": model_name}, 200


@app.post("/predict", tags=[predict_tag], responses={200: PredictionSchema})
def predict(body: PatientSchema):
    """Recebe os dados clínicos de um paciente e devolve a predição do modelo.

    Os dados recebidos não são gravados em banco nem em log: são usados apenas
    para a predição e descartados (minimização de dados, LGPD).
    """
    result = predict_patient(heart_model, body.model_dump())
    logger.info("Predição realizada: classe %s", result["prediction"])
    return PredictionSchema(**result).model_dump(), 200


if __name__ == "__main__":
    app.run(debug=False, port=5000)
