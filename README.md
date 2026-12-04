# Portfólio de Ciência de Dados: Pós-Graduação no Insper

Projetos desenvolvidos durante a pós-graduação em Ciência dos Dados no Insper (PADS). Eles cobrem modelagem preditiva, *deep learning*, aprendizado não supervisionado e engenharia de dados, em **Python** e **R**.

## Projetos

| # | Projeto | Tipo de problema | Técnicas | Ferramentas | Resultado principal |
|---|---|---|---|---|---|
| 01 | [Classificação de dígitos manuscritos](01-classificacao-digitos-mnist/) | Classificação de imagens | MLP, CNN, BatchNorm, *data augmentation*, *ensemble* | Python, Keras | **99,67%** de acurácia no teste |
| 02 | [Segmentação de clientes de varejo](02-segmentacao-clientes/) | Clusterização | K-means, PCA, silhueta | R, tidyverse | 5 segmentos com ações de marketing |
| 03 | [Previsão de consumo de energia](03-previsao-consumo-energia/) | Regressão | Linear, Ridge, LASSO, árvore, *random forest* | R, tidymodels | Comparação de modelos por RMSE |
| 04 | [Previsão de encerramento de empresas](04-projeto-integrador-bisnode/) | Classificação binária | Elastic-Net, kNN, validação cruzada | Python, R | Pipeline completo, do tratamento à modelagem |

## Competências demonstradas

- **Modelagem:** regressão, classificação, regularização, métodos de árvore, redes neurais convolucionais, *ensembles*
- **Não supervisionado:** K-means, PCA, avaliação de clusters
- **Boas práticas:** divisão treino/validação/teste, validação cruzada, pré-processamento sem vazamento de dados, relatórios reprodutíveis em Quarto
- **Comunicação:** tradução dos resultados em recomendações de negócio

## Trabalhos em grupo

Os projetos 02 e 04 foram feitos em grupo. Os coautores aparecem no README de cada projeto.

## Dados

As bases não estão no repositório: algumas são do curso e outras são grandes. Cada projeto indica a fonte e onde colocar os arquivos (pasta `dados/`) para reproduzir.
