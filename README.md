# Atraso na entrega: 88% dos dias de atraso acontecem depois que o vendedor postou

Em 96 mil pedidos reais, atrasar derruba a nota do cliente de **4,29 para 2,27**. A reação natural é cobrar o vendedor, mas só **12%** dos dias de atraso já existiam na postagem.

![Resultado](images/hero.png)

## Problema
Quando a entrega atrasa, alguém é cobrado, e nem sempre é quem causou. **Eu cobro o vendedor, troco a transportadora ou mudo o prazo que prometo?** Na obra eu fazia a mesma pergunta antes de apontar o culpado pelo estouro: era o preço ou a quantidade?

## Dados
- **Fonte:** [olist/work-at-olist-data](https://github.com/olist/work-at-olist-data). **Dados reais** e anonimizados de um marketplace brasileiro, de 2016 a 2018.
- **Recorte:** 96.469 pedidos entregues, com data de postagem e de entrega.

| Termo | Significado |
|---|---|
| Atrasou | Chegou depois do dia prometido ao cliente |
| Postou tarde | O vendedor entregou à transportadora depois do prazo dele |
| Rota | Estado do vendedor → estado do cliente |
| P95 | Prazo que 95% dos pedidos da rota cumpriram |

## Abordagem
1. **SQL (DuckDB):** um pedido por linha, com CTE, `ROW_NUMBER()` para a última avaliação e soma acumulada para a curva ABC dos vendedores.
2. **Separar os dias de atraso:** o que já existia na postagem é do vendedor, o resto aconteceu depois.
3. **Teste do prazo por rota:** P95 calculado com 2017 e testado em 2018.
4. **Comparação justa:** dar a mesma quantidade média de dias extras para todos, sem olhar rota.

## Resultados
| Pergunta | Resultado |
|---|---|
| Quanto atrasa | 6,8% dos pedidos (6.533) |
| Quanto custa | Nota de 4,29 para 2,27; 62% dos atrasados dão nota 1 ou 2 |
| Onde nasce | 72% dos atrasados foram postados no prazo; **88% dos dias** vêm depois da postagem |
| Vendedores | 83 (2,8%) concentram metade das postagens atrasadas |
| Rotas | SP → RJ atrasa 14,1%, três vezes SP → SP, e soma 18% dos atrasos |

| Régua de prazo, testada em 2018 | Prazo médio | Atraso | SP → RJ, prazo | SP → RJ, atraso |
|---|---|---|---|---|
| Atual | 23,4 dias | 7,7% | 28,7 | 15,8% |
| Mesmos dias extras para todos | 25,7 dias | 6,0% | 31,0 | 13,8% |
| **Por rota (P95)** | 25,7 dias | **5,3%** | 37,0 | **7,5%** |

## Conclusão
Cobrar todos os vendedores ataca 12% do problema. O prazo por rota ajuda, mas a maior parte da melhora vem simplesmente de prometer mais dias. O ganho de verdade está nas rotas difíceis, como SP → RJ.

## Limitações
- Os 88% juntam transporte lento e prazo mal calculado. Separar os dois exige rastreio por etapa.
- Prometer mais dias pode vender menos, e a base não mostra quem desistiu da compra.
- Parte dos pedidos de dezembro de 2017 só foi entregue em janeiro, e entrou no cálculo da régua.

## Próximos passos
- Testar o prazo maior em poucas rotas, com grupo de controle, medindo venda e nota
- Prazo por pedido, com rota, época, peso e categoria
- Painel com as rotas e os 83 vendedores

## Tecnologias
SQL (DuckDB) · Python (pandas, matplotlib) · IA

## Como rodar
Abra `delivery_delay.ipynb` no Google Colab e clique em "Executar tudo". Os dados são baixados na primeira execução.

---
*Construído com apoio de IA; a pergunta de negócio, as decisões e as conclusões são minhas.*
