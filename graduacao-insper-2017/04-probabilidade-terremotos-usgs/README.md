# Probabilidade aplicada a abalos sísmicos: terremotos ou testes nucleares?

**Disciplina:** Ciência dos Dados (Insper, 2017) · **Trabalho:** individual · **Stack:** Python, pandas, SciPy, matplotlib

> Repositório original: [lucasn123/CD_2017_2_Luca_Nascimento](https://github.com/lucasn123/CD_2017_2_Luca_Nascimento)

## Problema

Usar os registros do USGS (Serviço Geológico dos EUA) de abalos sísmicos significativos, com magnitude ≥ 5,5, entre 1965 e 2016, para avaliar a probabilidade de que abalos detectados no hemisfério Norte sejam testes nucleares.

## Abordagem

- **Engenharia de variáveis:** criação do hemisfério (Norte/Sul) a partir da latitude.
- **Ajuste de distribuição:** exponencial ajustada à magnitude com o SciPy, sobreposta ao histograma.
- **Probabilidade condicional:** tabelas cruzadas normalizadas entre hemisfério, tipo de evento e tipo de magnitude.
- **Análise bivariada e descritiva:** dispersão e correlação entre o erro de magnitude e a profundidade, e *boxplots* de latitude e longitude.

## Principais resultados (23.412 eventos)

- **Distribuição exponencial da magnitude:** `loc` = 5,5, o limiar de corte da base, e `scale` ≈ 0,38. A frequência dos abalos cai exponencialmente acima do limiar.
- **P(explosão nuclear | hemisfério Norte) ≈ 0,94%**, contra 0,59% no Sul.
- **Um abalo com magnitude do tipo MB, classificado como explosão nuclear,** tem maior probabilidade de ter ocorrido no **hemisfério Norte**.
- **Erro de magnitude e profundidade** quase não têm correlação (r ≈ −0,08).

## O que eu faria diferente hoje

- **Aplicar o Teorema de Bayes completo na última pergunta.** A resposta original comparou P(MB e explosão | hemisfério) entre os hemisférios, sem pesar pela probabilidade de cada hemisfério. Refazendo com Bayes, a conclusão se mantém: o Norte continua mais provável, com cerca de 55% contra 45%. Mesmo assim, o raciocínio completo deveria estar explícito.
- **Revisar o texto contra o código.** Numa das respostas, o texto diz 54,25%, mas o cálculo dá 45,25%.
- **Usar operações vetorizadas** (`np.where`) em vez de laços para criar colunas. Além de mais rápido, isso evita desalinhamentos quando há latitudes exatamente iguais a zero.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| [`probabilidade_terremotos.ipynb`](probabilidade_terremotos.ipynb) | Notebook com as questões, o código e as interpretações (Python 3, 2017) |
| [`dados/earthquake.csv`](dados/earthquake.csv) | Abalos significativos de 1965 a 2016 (USGS; também publicado no Kaggle como *Significant Earthquakes, 1965–2016*) |
