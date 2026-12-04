# Pós-Graduação em Ciência dos Dados: Insper PADS (2026–2027, em andamento)

[← voltar ao portfólio](../)

Projetos desenvolvidos durante a pós-graduação em Ciência dos Dados no Insper (PADS). Eles cobrem modelagem preditiva, *deep learning*, aprendizado não supervisionado e engenharia de dados, em **Python** e **R**.

## Projetos

| # | Projeto | Tipo de problema | Técnicas | Ferramentas | Resultado principal |
|---|---|---|---|---|---|
| 01 | [Classificação de dígitos manuscritos](01-classificacao-digitos-mnist/) | Classificação de imagens | MLP, CNN, BatchNorm, *data augmentation*, *ensemble* | Python, Keras | **99,67%** de acurácia no teste |
| 02 | [Segmentação de clientes de varejo](02-segmentacao-clientes/) | Clusterização | K-means, PCA, silhueta | R, tidyverse | 5 segmentos com ações de marketing |
| 03 | [Previsão de consumo de energia](03-previsao-consumo-energia/) | Regressão | Linear, Ridge, LASSO, árvore, *random forest* | R, tidymodels | LASSO com R² de **0,79** no teste (RMSE de 39 kWh) |
| 04 | [Previsão de encerramento de empresas](04-projeto-integrador-bisnode/) | Classificação binária desbalanceada | Random Forest, XGBoost, Elastic-Net, logística, kNN | Python, R | Random Forest com **82% de sensibilidade** (AUC 0,856) |

## Relatórios online

- [Classificação de dígitos com redes neurais](https://lucasn123.github.io/Portfolio/pos-graduacao-insper-pads/01-classificacao-digitos-mnist/relatorio.html)
- [Segmentação de clientes de varejo](https://lucasn123.github.io/Portfolio/pos-graduacao-insper-pads/02-segmentacao-clientes/relatorio.html)
- [Previsão de consumo de energia](https://lucasn123.github.io/Portfolio/pos-graduacao-insper-pads/03-previsao-consumo-energia/relatorio.html)
- [Previsão de encerramento de empresas: tratamento](https://lucasn123.github.io/Portfolio/pos-graduacao-insper-pads/04-projeto-integrador-bisnode/01_tratamento_dados.html) · [modelagem](https://lucasn123.github.io/Portfolio/pos-graduacao-insper-pads/04-projeto-integrador-bisnode/02_modelagem.html)

## Competências demonstradas

- **Modelagem:** regressão, classificação, regularização, métodos de árvore, redes neurais convolucionais, *ensembles*
- **Não supervisionado:** K-means, PCA, avaliação de clusters
- **Boas práticas:** divisão treino/validação/teste, validação cruzada, pré-processamento sem vazamento de dados, relatórios reprodutíveis em Quarto
- **Comunicação:** tradução dos resultados em recomendações de negócio

## Trabalhos em grupo

Os projetos 02 e 04 foram feitos em grupo. O README de cada um lista os coautores e descreve a minha contribuição.

## Dados

As bases usadas estão incluídas em cada projeto (pasta `dados/`). São bases públicas ou didáticas, sem dados pessoais. A única exceção são os modelos treinados do projeto 01, que o relatório consegue regenerar.
