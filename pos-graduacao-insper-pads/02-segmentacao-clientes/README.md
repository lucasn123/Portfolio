# Segmentação estratégica de clientes de varejo

**Disciplina:** Aprendizagem Estatística de Máquina 2 · **Trabalho em grupo:** Jacqueline Ito, Luca Nascimento e Marcelo Goulart · **Stack:** R, tidyverse, K-means, PCA, Quarto

**Minha contribuição:** toda a modelagem e a análise, exceto a análise descritiva inicial: padronização, as duas abordagens de clusterização (K-means → PCA e PCA → K-means), a comparação por silhueta, a interpretação dos segmentos e as recomendações de negócio.

## Problema

Agrupar os cerca de 60 mil clientes de uma rede de supermercados (case Pão de Açúcar) a partir do perfil, do engajamento e do gasto por categoria. O objetivo é personalizar campanhas de marketing e criar ofertas que aumentem o ticket médio.

## Abordagem

- Análise descritiva, correlações e padronização das 11 variáveis de segmentação.
- **K-means → PCA:** clusterização nas variáveis originais, com o PCA usado só para visualizar.
- **PCA → K-means:** clusterização sobre as componentes principais (2 componentes e as que somam 80% da variância).
- Comparação das abordagens pela silhueta média e pela interpretabilidade dos grupos.

## Principais conclusões

- O K-means nas 11 variáveis e o K-means nas 4 componentes principais chegam praticamente aos mesmos grupos. Com só 2 componentes, os segmentos "vinho" e "queijo" se fundem, e some uma diferença que importa para o negócio.
- **Cinco segmentos**, cada um com uma ação de marketing sugerida:

| Segmento | Ação sugerida |
|---|---|
| Inativos / em churn | Reativação com cupons e promoções |
| Consumidores de cerveja | Combos de churrasco e venda cruzada com mercearia |
| Cesta equilibrada | Venda cruzada de vinho com queijo |
| Consumidores ávidos de vinho | Clube do vinho e anúncios de importados |
| Negócios de alimentação / *heavy users* | Programa de fidelidade e cashback |

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| [`relatorio.pdf`](relatorio.pdf) | Relatório final (abre direto no GitHub) |
| [**📄 Ver relatório online**](https://lucasn123.github.io/Portfolio/pos-graduacao-insper-pads/02-segmentacao-clientes/relatorio.html) | Mesmo relatório em HTML, com o código ([`relatorio.html`](relatorio.html)) |
| [`case_clientes.qmd`](case_clientes.qmd) | Código-fonte em Quarto/R |

## Dados

[`dados/clientes_pda.csv`](dados/clientes_pda.csv): base didática fornecida pelo curso, com 60 mil clientes e 11 variáveis (idade, renda, score, engajamento e gasto em 6 meses por categoria). Não tem identificação pessoal.
