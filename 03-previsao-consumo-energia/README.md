# Previsão de consumo de energia residencial

**Disciplina:** Aprendizagem Estatística de Máquina 2 · **Trabalho:** individual · **Stack:** R, tidymodels, ranger, glmnet, vip

## Problema

Prever o consumo de energia (kWh) de imóveis a partir das características do imóvel e dos moradores (problema de regressão).

## Abordagem

- **Análise exploratória:** tipos de variáveis, distribuições e diagnóstico de valores faltantes, incluindo um teste para saber se a ausência do dado está relacionada ao consumo.
- **Divisão em treino, validação e teste.** A receita de pré-processamento é estimada só no treino, para evitar vazamento de dados. Ela imputa faltantes por moda e mediana, normaliza, cria dummies e remove uma variável com 72% de faltantes.
- **Cinco modelos** com hiperparâmetros escolhidos por validação cruzada: regressão linear, Ridge, LASSO, árvore de decisão e floresta aleatória.
- **Comparação do RMSE** no treino, na validação cruzada, na validação e no teste, para identificar *overfitting*. Inclui gráficos de observado × predito e de importância das variáveis.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| [`previsao_consumo_energia.qmd`](previsao_consumo_energia.qmd) | Análise completa em Quarto/R |

## Dados

[`dados/Consumo_Energia_Dados.txt`](dados/Consumo_Energia_Dados.txt): base didática fornecida pelo curso, separada por tabulação, com uma linha por imóvel e o consumo em kWh.
