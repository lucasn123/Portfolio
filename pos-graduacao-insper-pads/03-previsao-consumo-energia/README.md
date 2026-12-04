# Previsão de consumo de energia residencial

**Disciplina:** Aprendizagem Estatística de Máquina 2 · **Trabalho:** individual · **Stack:** R, tidymodels, ranger, glmnet, vip

## Problema

Prever o consumo de energia (kWh) de imóveis a partir das características do imóvel e dos moradores (problema de regressão).

## Abordagem

- **Análise exploratória:** tipos de variáveis, distribuições e diagnóstico de valores faltantes, incluindo um teste para saber se a ausência do dado está relacionada ao consumo.
- **Divisão em treino, validação e teste.** A receita de pré-processamento é estimada só no treino, para evitar vazamento de dados. Ela imputa faltantes por moda e mediana, normaliza, cria dummies e remove uma variável com 72% de faltantes.
- **Cinco modelos** com hiperparâmetros escolhidos por validação cruzada: regressão linear, Ridge, LASSO, árvore de decisão e floresta aleatória.
- **Comparação do RMSE** no treino, na validação cruzada, na validação e no teste, para identificar *overfitting*. Inclui gráficos de observado × predito e de importância das variáveis.

## Resultados (RMSE em kWh; menor é melhor)

| Modelo | Treino | Validação cruzada | Validação | **Teste** | R² no teste |
|---|---:|---:|---:|---:|---:|
| **LASSO** | 39,7 | 40,4 | 36,6 | **39,0** | **0,788** |
| Regressão linear | 39,7 | 40,4 | 36,5 | 39,2 | 0,786 |
| Ridge | 40,3 | 41,0 | 37,6 | 39,4 | 0,785 |
| Floresta aleatória | 20,1 | 50,4 | 47,3 | 45,3 | 0,731 |
| Árvore de decisão | 44,5 | 62,0 | 58,9 | 59,5 | 0,536 |

**Conclusões:**
- **Os modelos lineares venceram.** LASSO, regressão linear e Ridge ficaram praticamente empatados, com RMSE de cerca de 39 kWh e R² de cerca de 0,79 no teste. A relação entre as características do imóvel e o consumo é bem capturada por um modelo linear, e o LASSO ainda tem a vantagem de selecionar variáveis.
- **A floresta aleatória mostra *overfitting* claro.** O RMSE é 20 kWh no treino e mais de 45 kWh fora dele. Comparar o erro em todos os conjuntos, e não só no teste, deixou isso evidente.
- Os erros na validação cruzada, na validação e no teste são parecidos para os modelos lineares, o que indica estimativas de desempenho estáveis.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| [**📄 Ver relatório online**](https://lucasn123.github.io/Portfolio/pos-graduacao-insper-pads/03-previsao-consumo-energia/relatorio.html) | Relatório renderizado, com gráficos e tabelas ([`relatorio.html`](relatorio.html)) |
| [`previsao_consumo_energia.qmd`](previsao_consumo_energia.qmd) | Análise completa em Quarto/R |

## Dados

[`dados/Consumo_Energia_Dados.txt`](dados/Consumo_Energia_Dados.txt): base didática fornecida pelo curso, separada por tabulação, com uma linha por imóvel e o consumo em kWh.
