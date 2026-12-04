# Acesso à internet e TVs de tela fina por região: PNAD 2013

**Disciplina:** Ciência dos Dados (Insper, 2017) · **Trabalho:** individual · **Stack:** Python, pandas, matplotlib

> Repositório original: [lucasn123/CD_2017_2_Luca_Nascimento](https://github.com/lucasn123/CD_2017_2_Luca_Nascimento)

## Problema

Como o acesso à internet pela televisão e a posse de TVs de tela fina variam entre as regiões do Brasil? Os dados são os da Pesquisa Nacional por Amostra de Domicílios (PNAD) de 2013, do IBGE.

## Abordagem

1. **Seleção das variáveis** do questionário de domicílios: número de TVs de tela fina, TV por assinatura, acesso à internet e acesso à internet pela TV.
2. **Limpeza:** só domicílios particulares permanentes, sem valores faltantes, e recodificação das variáveis categóricas.
3. **Agrupamento das UFs** em quatro regiões: Norte, Nordeste, Centro-Oeste e Sul-Sudeste.
4. **Tabelas cruzadas normalizadas** e gráficos de barras por região, mais um histograma do número de TVs finas por domicílio.

## Resultados (domicílios com acesso à internet)

| Região | Acesso à internet pela TV | Sem nenhuma TV fina |
|---|---:|---:|
| Norte | 1,5% | 43,1% |
| Nordeste | 2,0% | 39,2% |
| Sul-Sudeste | 3,0% | 32,5% |
| Centro-Oeste | 3,9% | 35,2% |

- Acessar a internet pela TV ainda era raro em 2013: menos de 4% dos domicílios conectados, em todas as regiões.
- O **Norte** é a região com mais domicílios conectados sem nenhuma TV fina (43%). O Nordeste, que costuma ser visto como menos equipado, vem atrás.

## O que eu faria diferente hoje

Este foi o meu primeiro projeto de análise de dados. Ao revisá-lo para o portfólio, encontrei problemas que hoje eu evitaria:
- **Rótulo trocado na conclusão.** Uma das tabelas foi comentada como "Norte", mas era do Centro-Oeste. Por isso a conclusão original diz que o Norte lidera no acesso à internet pela TV, quando na verdade o Norte tem a **menor** taxa (1,5%) e o Centro-Oeste a maior (3,9%). A tabela acima já mostra os valores corretos. Hoje eu geraria as tabelas num laço sobre as regiões, em vez de repetir código, e esse tipo de erro não aconteceria.
- **"Maioria" contra "maior parcela".** Os 43% do Norte são a maior parcela entre as categorias, não a maioria absoluta dos domicílios.
- **Pesos amostrais.** A PNAD é uma amostra complexa. Para estimar proporções da população, cada domicílio deve ser ponderado pelo seu peso de expansão. Os números acima são da amostra, sem ponderação.
- **Recorte implícito.** O filtro de faltantes deixou só os domicílios com internet, porque a pergunta sobre acesso pela TV só vale para eles. Os resultados descrevem esses domicílios, não o total, e isso deveria estar explícito na análise.
- **Comparar 2013 e 2015.** As duas bases estavam disponíveis. Uma comparação temporal mostraria a evolução do acesso, que é mais interessante que um retrato de um único ano.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| [`analise_pnad_2013.ipynb`](analise_pnad_2013.ipynb) | Notebook com código, gráficos e conclusão (Python 3, 2017) |
| [`dados/DOM2013csv.zip`](dados/DOM2013csv.zip) | Microdados de domicílios da PNAD 2013 (IBGE), compactados. O notebook lê o `.zip` diretamente |
| [`dados/dicionario_variaveis_pnad_2013.xls`](dados/dicionario_variaveis_pnad_2013.xls) | Dicionário de variáveis do IBGE |
