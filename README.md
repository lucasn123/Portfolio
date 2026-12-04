# Portfólio de Ciência de Dados: Luca Nascimento

Projetos de ciência de dados e machine learning da graduação e da pós-graduação no Insper. Vão de classificadores Naive Bayes escritos do zero até redes neurais convolucionais, com modelagem preditiva, NLP e aprendizado não supervisionado, em **Python** e **R**.

## Pós-graduação em Ciência dos Dados: Insper PADS (2026–2027, em andamento)

| Projeto | Tipo de problema | Técnicas | Resultado principal | Relatório |
|---|---|---|---|---|
| [Classificação de dígitos manuscritos](pos-graduacao-insper-pads/01-classificacao-digitos-mnist/) | Classificação de imagens | CNN, BatchNorm, *data augmentation*, *ensemble* (Keras) | **99,67%** de acurácia no teste | [📄 online](https://lucasn123.github.io/Portfolio/pos-graduacao-insper-pads/01-classificacao-digitos-mnist/relatorio.html) |
| [Previsão de encerramento de empresas](pos-graduacao-insper-pads/04-projeto-integrador-bisnode/) | Classificação binária desbalanceada | Random Forest, XGBoost, Elastic-Net, logística, kNN | Random Forest com **82% de sensibilidade** (AUC 0,856) | [📄 online](https://lucasn123.github.io/Portfolio/pos-graduacao-insper-pads/04-projeto-integrador-bisnode/02_modelagem.html) |
| [Segmentação de clientes de varejo](pos-graduacao-insper-pads/02-segmentacao-clientes/) | Clusterização | K-means, PCA, silhueta | 5 segmentos com ações de marketing | [📄 online](https://lucasn123.github.io/Portfolio/pos-graduacao-insper-pads/02-segmentacao-clientes/relatorio.html) |
| [Previsão de consumo de energia](pos-graduacao-insper-pads/03-previsao-consumo-energia/) | Regressão | Linear, Ridge, LASSO, árvore, *random forest* (tidymodels) | LASSO com R² de **0,79** no teste | [📄 online](https://lucasn123.github.io/Portfolio/pos-graduacao-insper-pads/03-previsao-consumo-energia/relatorio.html) |

## Graduação: Ciência dos Dados, Insper (2017)

| Projeto | Tipo de problema | Técnicas | Resultado principal |
|---|---|---|---|
| [Detecção de fraudes em transações](graduacao-insper-2017/01-deteccao-fraudes-naive-bayes/) | Classificação binária desbalanceada | Naive Bayes Gaussiano e Multinomial | 86% das fraudes detectadas |
| [Classificador de relevância de tweets](graduacao-insper-2017/02-classificador-tweets-naive-bayes/) | Classificação de texto (NLP) | Naive Bayes implementado do zero, API do Twitter | 76% de acurácia e 89% de precisão |
| [Acesso à internet e TVs finas por região (PNAD)](graduacao-insper-2017/03-acesso-internet-tv-pnad/) | Análise exploratória | pandas, tabelas cruzadas, visualização | Comparação regional com microdados do IBGE |
| [Probabilidade aplicada a abalos sísmicos](graduacao-insper-2017/04-probabilidade-terremotos-usgs/) | Probabilidade e estatística | Ajuste de distribuição (SciPy), probabilidade condicional | Abalo nuclear tipo MB: Norte mais provável |

Os projetos de 2017 trazem uma seção **"O que eu faria diferente hoje"**, com uma revisão crítica feita depois da pós.

## Competências

- **Modelagem supervisionada:** regressão, classificação, regularização (Ridge, LASSO, Elastic-Net), árvores, *bagging* e *boosting*, Naive Bayes
- **Deep learning:** redes densas e convolucionais, regularização, *ensembles* (TensorFlow/Keras)
- **Não supervisionado:** K-means, PCA, avaliação de clusters
- **Estatística e análise exploratória:** probabilidade condicional, Teorema de Bayes, ajuste de distribuições, microdados de pesquisas do IBGE
- **NLP:** coleta via API, limpeza de texto, classificação de texto
- **Avaliação:** validação cruzada, treino/validação/teste sem vazamento de dados, métricas para classes desbalanceadas, otimização do ponto de corte
- **Ferramentas:** Python (pandas, scikit-learn, Keras), R (tidyverse, tidymodels), Quarto, Jupyter, Git

## Trabalhos em grupo

Vários projetos foram feitos em grupo. O README de cada um lista os coautores e descreve a minha contribuição.
