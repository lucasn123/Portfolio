# Classificação de dígitos manuscritos com redes neurais

**Disciplina:** Aprendizagem Estatística de Máquina 2 · **Trabalho:** individual · **Stack:** Python, TensorFlow/Keras, NumPy, pandas, Quarto

## Problema

Classificar imagens de dígitos manuscritos (0 a 9) do conjunto [MNIST](https://keras.io/api/datasets/mnist/): 70 mil imagens em tons de cinza de 28×28 pixels. Depois, usar o modelo final para prever os rótulos de 6.000 imagens de uma base de avaliação fornecida pelo curso.

## Abordagem

A construção foi incremental. Cada etapa ataca uma limitação observada na anterior:

1. **MLP (baseline):** rede densa sobre os pixels achatados.
2. **CNN simples:** convoluções para aproveitar a estrutura espacial da imagem.
3. **CNN profunda:** mais camadas, *batch normalization*, *dropout* e *data augmentation*.
4. **Ensemble de 5 CNNs:** média das probabilidades, para reduzir a variância entre execuções.

Um detalhe importante: a base de avaliação foi gerada em R, que armazena matrizes por coluna. Por isso a reconstrução das imagens usa `reshape(..., order="F")`. Sem isso, os dígitos saem transpostos.

## Resultados (conjunto de teste do MNIST, 10.000 imagens)

| Modelo | Parâmetros | Acurácia no teste |
|---|---:|---:|
| MLP | 535.818 | 98,04% |
| CNN simples | 225.034 | 99,30% |
| CNN profunda | 388.266 | 99,59% |
| **Ensemble de 5 CNNs** | | **99,67%** (33 erros) |

Trocar a rede densa por uma convolucional foi o maior ganho: o erro caiu de cerca de 2% para 0,7%, **com menos parâmetros**.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| [`relatorio.qmd`](relatorio.qmd) | Relatório completo em Quarto (código + análise) |
| [**📄 Ver relatório online**](https://lucasn123.github.io/Portfolio/pos-graduacao-insper-pads/01-classificacao-digitos-mnist/relatorio.html) | Relatório renderizado ([`relatorio.html`](relatorio.html)) |
| [`mnist_redes_neurais.ipynb`](mnist_redes_neurais.ipynb) | Notebook de treinamento (Google Colab, GPU T4) |
| [`salvar_artefatos.py`](salvar_artefatos.py) | Salva modelos, históricos e probabilidades após o treino |
| [`resultados/`](resultados/) | Métricas e históricos de treinamento de cada modelo |

## Como reproduzir

O MNIST é baixado automaticamente pelo Keras. A base de avaliação do curso está em [`base_avaliacao.csv.gz`](base_avaliacao.csv.gz), que o relatório lê diretamente. Sem a pasta `artefatos/` com os modelos treinados (cerca de 40 MB, também fora do repositório), o relatório refaz todo o treinamento ao ser renderizado: cerca de 45 minutos em GPU.
