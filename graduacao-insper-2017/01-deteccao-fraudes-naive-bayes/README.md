# Detecção de fraudes em transações financeiras com Naive Bayes

**Disciplina:** Ciência dos Dados (Insper, 2017) · **Trabalho em grupo:** Luca Nascimento, Rodrigo Crespo e Vitor Parizotto · **Stack:** Python, pandas, scikit-learn

**Minha contribuição** (segundo o histórico de *commits*): criação do *dataframe* com a amostra balanceada, divisão em treino e teste, e primeira versão do classificador Naive Bayes Gaussiano. Vitor Parizotto fez a matriz de confusão e o modelo Multinomial, e Rodrigo Crespo preparou a base e escreveu a conclusão.

> Repositório original do grupo: [rodrigocrespo/Projeto-Final-de-CD](https://github.com/rodrigocrespo/Projeto-Final-de-CD)

## Problema

Qual variante do classificador Naive Bayes identifica melhor transações bancárias fraudulentas?

## Dados

[PaySim](https://www.kaggle.com/datasets/ealaxi/paysim1): base sintética, gerada a partir de registros reais de transações de dinheiro móvel, com cerca de 6,3 milhões de transações. As fraudes representam só 0,13% delas. O arquivo tem cerca de 470 MB e não está no repositório. Para rodar o notebook, baixe a base do Kaggle e salve como `databasePJF.csv`.

## Abordagem

1. **Balanceamento por subamostragem:** todas as fraudes, mais 25.000 transações legítimas sorteadas. A amostra ficou com cerca de 25% de fraudes.
2. **Divisão:** 20.000 transações para treino e 5.000 para teste.
3. **Dois classificadores** com as variáveis numéricas da transação (valor, saldos de origem e destino antes e depois, e passo de tempo):
   - **Naive Bayes Gaussiano**
   - **Naive Bayes Multinomial**
4. **Avaliação** pela matriz de confusão no conjunto de teste.

## Resultados (conjunto de teste: 5.000 transações, 1.248 fraudes)

| Modelo | Acurácia | Sensibilidade (fraudes detectadas) | Precisão |
|---|---:|---:|---:|
| Naive Bayes Gaussiano | **80,9%** | 28,0% | **86,4%** |
| Naive Bayes Multinomial | 68,6% | **86,1%** | 43,5% |

**Leitura dos resultados:** os dois modelos fazem escolhas opostas. O Gaussiano erra pouco quando acusa uma fraude, mas deixa passar 72% delas. O Multinomial detecta 86% das fraudes, à custa de muitos alarmes falsos. Num sistema antifraude, deixar a fraude passar costuma custar mais caro, o que favorece o Multinomial, ou um ajuste do ponto de corte.

**Achado exploratório:** todas as fraudes da base aparecem em dois tipos de operação, `TRANSFER` e `CASH_OUT`. Nenhuma ocorre em pagamentos, depósitos ou débitos.

## O que eu faria diferente hoje

Este foi um dos meus primeiros projetos de ciência de dados. Olhando agora, com a pós-graduação:
- **Dividir em treino e teste antes de balancear.** Aqui o teste herdou os 25% de fraudes da amostra, o que não representa a proporção real (0,13%) e superestima a precisão em produção.
- **Avaliar com métricas para classes desbalanceadas** (AUC, curva precisão-sensibilidade, F1) e **otimizar o ponto de corte**, como fiz no [Projeto Integrador da pós](../../pos-graduacao-insper-pads/04-projeto-integrador-bisnode/).
- **Usar o tipo de transação como variável**, já que ele separa as fraudes quase perfeitamente, e criar variáveis como a diferença entre o saldo esperado e o observado.
- **Comparar com modelos mais fortes para dados tabulares**, como regressão logística, Random Forest e gradient boosting. O Multinomial, além disso, foi pensado para contagens, não para valores contínuos.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| [`deteccao_fraudes.ipynb`](deteccao_fraudes.ipynb) | Notebook com código, saídas e conclusão (Python 3, 2017) |
