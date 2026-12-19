# Roteiro do vídeo (até 3 minutos)

Deixe abertos antes de gravar: o notebook no Colab (já executado), um terminal na pasta `api/`, o Swagger em `http://127.0.0.1:5000` e o `front/index.html` no navegador.

| Tempo | O que mostrar | O que falar |
|---|---|---|
| 0:00–0:20 | README no GitHub | Apresente o problema: prever doença cardíaca com a base Heart Disease Cleveland, da UCI, e mostre as três partes do repositório (notebook, API e front-end). |
| 0:20–1:00 | Notebook no Colab | Role rapidamente pelas seções: carga pela URL, holdout, tabela da linha de base (KNN e SVM melhoram com escala), tabela da otimização, matriz de confusão e a exportação com SHA-256. Diga qual modelo venceu e as métricas no teste. |
| 1:00–1:20 | Terminal | Rode `python app.py` e mostre a mensagem de modelo carregado. Abra o Swagger e mostre as rotas `/health` e `/predict`. |
| 1:20–2:10 | Front-end | Mostre o selo "API online". Clique em **Exemplo: alto risco** → **Fazer predição** e mostre o resultado. Repita com **baixo risco**. Digite uma idade 300 para mostrar a validação. |
| 2:10–2:40 | Terminal | Rode `pytest -v` e explique os limiares (acurácia, recall, F1 e ROC AUC) e que o teste barra a implantação de um modelo que não os atinja. |
| 2:40–3:00 | README, seção Segurança | Cite a minimização de dados, a validação de entrada, a verificação do hash do modelo e a análise de k-anonimato do notebook. Encerre. |
