# Previsão de encerramento de empresas (Projeto Integrador)

**Disciplinas:** Computação para Ciência dos Dados + Aprendizagem Estatística de Máquina 1 · **Trabalho em grupo:** Caroline Vasconcelos Torres, David Young Mafra, Luca Nascimento, Marcelo Meireles Goulart e Vítor Garcia Comissoli · **Stack:** Python (pandas), R (tidymodels, ranger, glmnet, xgboost, kknn, pROC, vip)

**Minha contribuição:** participei da limpeza dos dados em Python e desenvolvi o modelo de **Random Forest**, escolhido pelo grupo como modelo final.

## Problema

Prever se uma empresa **deixará de operar em até 2 anos** usando o painel de empresas da Bisnode: dados contábeis e de gestão de empresas da Hungria entre 2005 e 2016. A variável resposta é **muito desbalanceada**: só cerca de 3% das empresas do teste encerram as atividades.

## Abordagem

1. **Tratamento dos dados em Python** ([`01_tratamento_dados.ipynb`](01_tratamento_dados.ipynb)): limpeza, tratamento de faltantes, criação da variável resposta e de indicadores financeiros (como a alavancagem), e exportação da base tratada para o R.
2. **Modelagem em R** ([`02_modelagem.qmd`](02_modelagem.qmd)): divisão treino/teste (70/30), remoção de variáveis com alta multicolinearidade, versões da base com e sem log e, por fim, cinco modelos comparados no mesmo conjunto de teste.

## Resultados (conjunto de teste)

| Modelo | AUC | Acurácia | Sensibilidade | Especificidade |
|---|---:|---:|---:|---:|
| XGBoost | 0,862 | 97,4% | 0,6% | 99,97% |
| **Random Forest (Bagging)** | **0,856** | 75,3% | **82,2%** | 75,1% |
| Elastic-Net | 0,852 | 92,7% | 42,6% | 94,0% |
| Regressão Logística (Stepwise) | 0,845 | 97,4% | n/d | 97,4% |
| kNN | 0,488 | 94,7% | 4,7% | 97,5% |

**Por que o Random Forest foi o modelo final, mesmo sem ter a maior AUC nem a maior acurácia:** com 97% das empresas ativas, um modelo que prevê "não vai fechar" para todas já acerta 97%. O XGBoost e a regressão logística chegam perto disso e quase não identificam as empresas que de fato encerram. No Random Forest, o ponto de corte foi otimizado pelo **índice de Youden** (o que maximiza sensibilidade + especificidade − 1) sobre a curva ROC. Assim, o modelo identifica **82% das empresas que fecham**, e esse é o objetivo do problema.

**Variáveis mais importantes:** as do balanço patrimonial (ativo total, ativo fixo, lucro antes de impostos, patrimônio líquido e passivo) pesam muito mais que as categóricas, como setor, região e idade da empresa.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| [`apresentacao.pdf`](apresentacao.pdf) | Slides da apresentação do projeto (abre direto no GitHub) |
| [`01_tratamento_dados.ipynb`](01_tratamento_dados.ipynb) | Tratamento dos dados em Python (Google Colab), com as saídas |
| [**📄 Ver tratamento online**](https://lucasn123.github.io/Portfolio/pos-graduacao-insper-pads/04-projeto-integrador-bisnode/01_tratamento_dados.html) | Notebook renderizado ([`01_tratamento_dados.html`](01_tratamento_dados.html)) |
| [`02_modelagem.qmd`](02_modelagem.qmd) | Modelagem e comparação em Quarto/R |
| [**📄 Ver modelagem online**](https://lucasn123.github.io/Portfolio/pos-graduacao-insper-pads/04-projeto-integrador-bisnode/02_modelagem.html) | Relatório de modelagem renderizado ([`02_modelagem.html`](02_modelagem.html)) |

## Dados

O painel Bisnode é público, do livro *Data Analysis for Business, Economics, and Policy* (Békés & Kézdi).

| Arquivo | Conteúdo |
|---|---|
| [`dados/cs_bisnode_panel.csv.gz`](dados/cs_bisnode_panel.csv.gz) | Base original, compactada porque o CSV tem 102 MB e passa do limite do GitHub. O pandas lê o `.gz` diretamente: `pd.read_csv("dados/cs_bisnode_panel.csv.gz")` |
| [`dados/bisnode_variable_names.xls`](dados/bisnode_variable_names.xls) | Dicionário de variáveis |
| [`dados/bisnode_R.csv`](dados/bisnode_R.csv) | Base tratada pelo notebook Python, usada na modelagem em R |

O notebook foi escrito para o Google Colab e lê a base do Google Drive. Para rodar localmente, troque o caminho no `read_csv` por `dados/cs_bisnode_panel.csv.gz`.
