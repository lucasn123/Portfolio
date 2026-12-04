# Previsão de encerramento de empresas (Projeto Integrador)

**Disciplinas:** Computação para Ciência dos Dados + Aprendizagem Estatística de Máquina 1 · **Trabalho em grupo:** Caroline Vasconcelos Torres, David Young Mafra, Luca Nascimento, Marcelo Meireles Goulart e Vítor Garcia Comissoli · **Stack:** Python (pandas), R (tidymodels, glmnet, kknn, pROC)

## Problema

Prever se uma empresa **deixará de operar em até 2 anos** usando o painel de empresas da Bisnode: dados contábeis e de gestão de empresas da Hungria de 2005 a 2016.

## Abordagem

1. **Tratamento dos dados em Python** ([`01_tratamento_dados.ipynb`](01_tratamento_dados.ipynb)): limpeza, criação da variável resposta, tratamento de faltantes e conversão de variáveis categóricas.
2. **Modelagem em R** ([`02_modelagem.qmd`](02_modelagem.qmd)):
   - divisão treino/teste (70/30) e remoção de variáveis com alta multicolinearidade;
   - **Elastic-Net** com α de 0 (Ridge) a 1 (LASSO) e λ escolhido por validação cruzada;
   - **kNN** com K ajustado por validação cruzada em 5 *folds*;
   - comparação dos modelos por AUC, acurácia, RMSE e BIC.

## Dados

O painel Bisnode é público, do livro *Data Analysis for Business, Economics, and Policy* (Békés & Kézdi). Os arquivos (`cs_bisnode_panel.csv`, cerca de 100 MB) não estão no repositório. Para rodar, coloque-os em `dados/`.
