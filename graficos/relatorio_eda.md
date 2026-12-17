# Relatório de Análise Exploratória — Cafeteria

## 1. Objetivo

Realizar uma análise exploratória dos dados de pedidos e produtos da cafeteria, identificando problemas de qualidade, padrões de comportamento e oportunidades de investigação.

## 2. Base analisada

- Arquivo de pedidos: `pedidos.csv`
- Arquivo de produtos: `produtos.csv`
- Junção realizada pela coluna `id_produto`, utilizando `left join`.
- Registros após a junção: **687**
- Colunas após a junção: **12**

## 3. Problemas encontrados

| Problema | Quantidade | Decisão |
|---|---:|---|
| Valores ausentes em `tempo_entrega_min` | 568 (82,68%) | Investigar por que os tempos não foram registrados antes de decidir como tratar. |
| Valores ausentes em `id_cliente` | 128 (18,63%) | Verificar se são pedidos de clientes não identificados ou falhas de cadastro. |
| Valores ausentes em `avaliacao` | 116 (16,89%) | Manter como ausentes, pois podem representar pedidos sem avaliação. |
| Linhas completamente duplicadas | 12 | Investigar os registros antes de remover, para evitar excluir pedidos legítimos. |
| Canais com grafias diferentes | 9 formas distintas | Padronizar espaços e letras maiúsculas/minúsculas após confirmar as categorias equivalentes. |
| Valores extremos em `tempo_entrega_min` | 3 | Investigar os registros antes de decidir se devem ser mantidos ou tratados. |
| Quantidades negativas ou muito elevadas | 3 negativas; mínimo: -1; máximo: 40 | Verificar se representam erros, devoluções ou pedidos especiais. |

## 4. Achados do negócio

1. O domingo apresenta o maior volume de pedidos, com 153 registros, seguido pelo sábado, com 137, e pela sexta-feira, com 119. Os dados indicam maior concentração de pedidos no final da semana.

2. A mediana do tempo de entrega é de 33 minutos, enquanto a média é de aproximadamente 43,91 minutos, sugerindo que os valores extremos influenciam o tempo médio.

3. A mediana da quantidade por pedido é de 1 unidade e 75% dos pedidos possuem até 2 unidades, indicando predominância de compras pequenas.

## 5. Gráficos gerados

As visualizações foram salvas na pasta `graficos/`:

- `01_histograma_tempo.png`: distribuição do tempo de entrega com e sem valores extremos.
- `02_boxplot_quantidade.png`: distribuição e possíveis valores atípicos da quantidade por pedido.
- `03_pedidos_por_dia.png`: quantidade de pedidos por dia da semana.

## 6. O que ainda não sabemos

- Se os tempos de entrega ausentes correspondem a pedidos sem entrega ou a falhas no registro.
- Se os 12 registros duplicados são erros de duplicação ou pedidos legítimos com informações iguais.
- Se os tempos extremos representam atrasos reais ou erros de preenchimento.
- Se as diferentes grafias dos canais representam exatamente as mesmas categorias.
- Se as quantidades negativas representam devoluções, cancelamentos ou erros de preenchimento.

## 7. Conclusão

A análise exploratória permitiu identificar problemas de qualidade nos dados e padrões importantes no comportamento dos pedidos. Antes de realizar análises mais avançadas ou desenvolver modelos de Machine Learning, será necessário investigar os registros inconsistentes e definir critérios de tratamento para os valores ausentes, duplicados e extremos.