# Classificador de relevância de tweets com Naive Bayes

**Disciplina:** Ciência dos Dados (Insper, 2017) · **Trabalho em dupla:** Luca Nascimento e André Neustein · **Stack:** Python, pandas, Tweepy (API do Twitter)

**Minha contribuição** (segundo o histórico de *commits*): fui o autor de 11 dos 14 *commits*, que incluem o notebook com o classificador Naive Bayes, a limpeza do texto, a avaliação no conjunto de teste e a conclusão. André Neustein montou as planilhas de dados.

> Repositório original da dupla: [andreneustein/analise_de_sentimentos](https://github.com/andreneustein/analise_de_sentimentos)

## Problema

Uma empresa quer monitorar o que se fala sobre o seu produto no Twitter, aqui a cerveja **Brahma**. A ideia é classificar automaticamente cada tweet como **relevante** (merece atenção da marca, seja elogio ou crítica) ou **irrelevante**.

## Abordagem

1. **Coleta** de 500 tweets em português com a API do Twitter (Tweepy). Os tweets foram embaralhados e divididos em 300 para treino e 200 para teste.
2. **Rotulagem manual** de cada tweet como relevante (`r`) ou irrelevante (`i`).
3. **Limpeza do texto:** remoção de pontuação, de menções (@) e de links.
4. **Naive Bayes implementado do zero**, sem biblioteca de machine learning: frequência das palavras em cada classe, suavização de Laplace e comparação das probabilidades das duas classes.

## Resultados (conjunto de teste: 200 tweets)

| | Previsto relevante | Previsto irrelevante |
|---|---:|---:|
| **Relevante de fato** | 49 (verdadeiro positivo) | 42 (falso negativo) |
| **Irrelevante de fato** | 6 (falso positivo) | 103 (verdadeiro negativo) |

- **Acurácia de 76%.**
- **Precisão de 89%:** quando o modelo marca um tweet como relevante, quase sempre acerta.
- **Sensibilidade de 54%:** perde quase metade dos tweets relevantes.

## O que eu faria diferente hoje

Foi o meu primeiro classificador. Com o que aprendi depois:
- **Remover *stopwords*** (artigos, preposições). Elas aparecem nas duas classes e, como já apontávamos na conclusão, foram a principal fonte de erro.
- **Corrigir a suavização de Laplace.** Na implementação, o tamanho do tweet é somado ao resultado da divisão: `(n+1)/N + len(tweet)`. A fórmula correta é `(n+1)/(N+V)`, com N = total de palavras da classe e V = tamanho do vocabulário. Também usaria a soma de log-probabilidades, para evitar *underflow* com textos longos.
- **Comparar com o `MultinomialNB` do scikit-learn** sobre TF-IDF e, hoje em dia, com modelos de linguagem pré-treinados em português (por exemplo, BERTimbau) ou um LLM com poucos exemplos.
- **Rotular uma base maior**, com mais de um anotador, para medir a concordância entre eles.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| [`classificador_tweets.ipynb`](classificador_tweets.ipynb) | Notebook com coleta, classificador, avaliação e conclusão (Python 3, 2017) |
| [`brahma.xlsx`](brahma.xlsx) | Tweets coletados e rotulados (abas Treinamento e Teste) |

**Privacidade:** nesta cópia, os @ de pessoas físicas nos tweets e nas saídas do notebook foram trocados por `@usuario`. Só perfis de marcas e veículos foram mantidos. Por isso, rodar o notebook de novo pode dar números ligeiramente diferentes dos registrados. Para rodar a coleta, é preciso ter credenciais próprias da API, num arquivo `auth.pass` que não vai para o repositório.
