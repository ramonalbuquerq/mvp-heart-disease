# CardioPredict – MVP de Predição de Doença Cardíaca

MVP da sprint **Qualidade, Segurança e Sistemas Inteligentes** (Pós-graduação em Engenharia de Software – PUC-Rio).

O projeto treina um modelo de machine learning que classifica se um paciente tem doença cardíaca a partir de dados clínicos e o disponibiliza em uma aplicação full stack simples: o back-end em Flask carrega o modelo de forma embarcada, e o front-end em HTML, CSS e JavaScript recebe os dados de um novo paciente e mostra a predição.

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ramonalbuquerq/mvp-heart-disease/blob/main/notebook/MVP_Doenca_Cardiaca.ipynb)

## Dataset

**Heart Disease – Cleveland** (UCI Machine Learning Repository): 303 pacientes, 13 atributos clínicos e a classe `AHD` (com ou sem doença cardíaca). A cópia usada está em [`data/heart.csv`](data/heart.csv), no formato com categorias por extenso publicado no livro *An Introduction to Statistical Learning*.

Créditos: Janosi, A., Steinbrunn, W., Pfisterer, M., & Detrano, R. (1988). *Heart Disease* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C52P4X

## Estrutura do repositório

```
mvp-heart-disease/
├── data/
│   └── heart.csv                      # dataset lido pelo notebook via URL raw
├── notebook/
│   └── MVP_Doenca_Cardiaca.ipynb      # relatório completo da criação do modelo (Colab)
├── api/                               # back-end Flask com o modelo embarcado
│   ├── app.py                         # rotas /, /health e /predict
│   ├── config.py                      # caminhos dos artefatos e CORS
│   ├── schemas.py                     # validação de entrada e saída (pydantic)
│   ├── model/
│   │   ├── loader.py                  # carga do .pkl com verificação SHA-256
│   │   ├── predictor.py               # predição de um paciente
│   │   └── evaluator.py               # métricas e requisitos de desempenho
│   ├── ml_model/
│   │   ├── heart_model.pkl            # pipeline exportado pelo notebook
│   │   └── heart_model.pkl.sha256     # hash do modelo
│   ├── tests/
│   │   ├── data/golden_dataset_heart.csv
│   │   ├── test_model_performance.py  # teste de desempenho do modelo (PyTest)
│   │   └── test_api.py                # testes da rota de predição
│   └── requirements.txt
├── front/
│   ├── index.html
│   ├── styles.css
│   └── scripts.js
└── docs/
    └── roteiro_video.md
```

## 1. Notebook de machine learning

Abra pelo botão **Abrir no Colab** acima e use **Ambiente de execução → Executar tudo**. O notebook lê o dataset da URL raw deste repositório e não precisa de configuração.

Etapas: definição do problema, análise exploratória, holdout estratificado 80/20, pipeline com imputação e one-hot encoding, comparação entre dados originais, normalização e padronização, modelagem com **KNN, Árvore de Classificação, Naive Bayes e SVM**, validação cruzada estratificada de 10 folds, otimização com `GridSearchCV`, avaliação no teste, exportação do modelo e reflexão sobre segurança.

**Resultado:** o modelo escolhido pela validação cruzada foi o **KNN** (k = 7, distância Manhattan, ponderado pela distância, dados padronizados), com acurácia de validação cruzada ≈ 0,84 e, no teste, **acurácia ≈ 0,87, recall ≈ 0,86 e ROC AUC ≈ 0,92**.

## 2. Back-end (API)

Requer Python 3.10 a 3.13 (as versões fixadas de scikit-learn, numpy e pandas são as mesmas do Google Colab usadas para gerar o modelo).

```bash
cd api
python -m venv .venv
# Windows: .venv\Scripts\activate    |    Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

A API sobe em `http://127.0.0.1:5000`. A raiz redireciona para a documentação Swagger, onde é possível testar as rotas:

| Método | Rota | Descrição |
|---|---|---|
| GET | `/health` | Situação da API e algoritmo carregado |
| POST | `/predict` | Recebe os 13 atributos clínicos e devolve a classe prevista e a probabilidade |

Exemplo de requisição:

```json
{
  "age": 62, "sex": 1, "chest_pain": "asymptomatic", "rest_bp": 145, "chol": 280,
  "fbs": 1, "rest_ecg": 2, "max_hr": 115, "ex_ang": 1, "oldpeak": 2.6,
  "slope": 2, "ca": 2, "thal": "reversable"
}
```

## 3. Front-end

Com a API rodando, abra o arquivo `front/index.html` no navegador (duplo clique). O selo no canto superior mostra se a API está online. Os botões **Exemplo: baixo risco** e **Exemplo: alto risco** preenchem o formulário com pacientes fictícios.

## 4. Teste automatizado do modelo

```bash
cd api
pytest -v
```

O teste `tests/test_model_performance.py` avalia o modelo no **golden dataset** (os 61 pacientes do conjunto de teste, que o modelo não viu no treino) e exige:

| Métrica | Mínimo | Motivo |
|---|---|---|
| Acurácia | 0,80 | patamar relatado na literatura para esta base |
| Recall | 0,80 | em triagem, deixar de identificar um doente é o erro mais grave |
| F1 | 0,80 | impede que o recall seja obtido com excesso de falsos positivos |
| ROC AUC | 0,85 | boa separação entre as classes, independente do limiar |

Os limiares ficam em `api/model/evaluator.py`. Há também um teste que confirma que um modelo trivial (que sempre prevê a classe majoritária) é reprovado.

### Como substituir o modelo com segurança

1. Execute o notebook no Colab e baixe `heart_model.pkl`, `heart_model.pkl.sha256` e `golden_dataset_heart.csv` pelo painel **Arquivos**.
2. Copie os dois primeiros para `api/ml_model/` e o terceiro para `api/tests/data/`.
3. Se a versão do scikit-learn, numpy ou pandas impressa no notebook for diferente da do `requirements.txt`, atualize o arquivo e reinstale as dependências.
4. Rode `pytest -v`. **Se algum teste de desempenho falhar, o modelo não deve ser implantado.**

## 5. Segurança

O problema envolve **dados de saúde**, que a LGPD trata como dados pessoais sensíveis. A seção 10 do notebook discute a anonimização da base (supressão de atributos, pseudoanonimização, generalização, perturbação, supressão de registros e k-anonimato, com uma demonstração do risco de reidentificação por idade e sexo). Na aplicação foram adotadas:

- **Minimização de dados:** só os 13 atributos clínicos são pedidos; não há nome, CPF ou contato, e a API recusa campos extras.
- **Sem armazenamento:** os dados recebidos não são gravados em banco nem em log.
- **Validação de entrada:** tipo e faixa de cada campo são validados pelo pydantic antes de chegar ao modelo.
- **Integridade do modelo:** a API só carrega o `.pkl` se o SHA-256 conferir, pois arquivos pickle podem executar código.
- **Saída segura no front-end:** o resultado é inserido com `textContent`, sem interpretar HTML.
- **CORS configurável:** em produção, defina a variável `CORS_ORIGINS` com o domínio do front-end.

> Ferramenta acadêmica de apoio à decisão. O resultado não substitui a avaliação médica.
