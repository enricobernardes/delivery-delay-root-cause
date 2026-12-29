# Atraso na entrega: 88% dos dias de atraso acontecem depois que o vendedor postou

Na obra, antes de apontar o culpado pelo estouro, eu perguntava se foi o preço ou a quantidade. Aqui a pergunta é a mesma, com 96 mil pedidos reais de um marketplace: **quando atrasa, eu cobro o vendedor, troco a transportadora ou mudo o prazo que prometo?**

Só 6,8% dos pedidos atrasam (6.533 de 96.469), mas a nota do cliente cai de **4,29 para 2,27**, e 62% dos atrasados dão nota 1 ou 2.

![Resultado](images/hero.png)

## Suspeito 1: o vendedor
É quem leva a culpa primeiro. Só que **72% dos pedidos atrasados foram postados no prazo**, e dos dias de atraso só **12%** já existiam na postagem.

Postar tarde pesa, o risco de atrasar sobe de 5,4% para 20,8%. Mas isso está concentrado, **83 vendedores (2,8%)** respondem por metade das postagens atrasadas. É conversa com 83, não regra nova para 3 mil.

## Suspeito 2: a rota
SP → RJ atrasa **14,1%**, três vezes SP → SP, e sozinha soma 18% dos atrasos. O prazo prometido não acompanha essa diferença.

## Suspeito 3: o prazo prometido
E se o prazo aprendesse com a rota? A régua nova promete o que 95% dos pedidos daquela rota cumpriram. Foi calculada com 2017 e testada em 2018, para não corrigir a prova com o próprio gabarito.

| Régua, testada em 2018 | Prazo médio | Atraso | SP → RJ, prazo | SP → RJ, atraso |
|---|---|---|---|---|
| Atual | 23,4 dias | 7,7% | 28,7 | 15,8% |
| Mesmos dias extras para todos | 25,7 dias | 6,0% | 31,0 | 13,8% |
| **Por rota** | 25,7 dias | **5,3%** | 37,0 | **7,5%** |

A linha do meio é a mais importante. Sem ela, parece que a régua por rota derrubou o atraso de 7,7% para 5,3%. Com ela, dá para ver que **a maior parte da melhora vem só de prometer mais dias**. Aprender com a rota vale 0,7 ponto no geral, e muito em SP → RJ.

## Veredito
Cobrar todos os vendedores ataca 12% do problema. Eu falaria com os 83, mudaria o prazo só nas rotas difíceis e mediria se vender com prazo maior espanta cliente.

## O que ficou sem resposta
- Os 88% juntam transporte lento e prazo mal calculado. Para separar os dois, falta rastreio por etapa.
- A base não mostra quem desistiu da compra por causa do prazo. Só um teste em poucas rotas, com grupo de controle, responde.
- Parte dos pedidos de dezembro de 2017 só foi entregue em janeiro, e entrou no cálculo da régua.

## Para rodar
`delivery_delay.ipynb` abre no Google Colab ("Executar tudo", os dados baixam sozinhos). `python -m pytest -q` confere os números deste texto, usando o SQL do próprio notebook.

Dados: [olist/work-at-olist-data](https://github.com/olist/work-at-olist-data), reais e anonimizados, 2016 a 2018. SQL no DuckDB, com CTE, `ROW_NUMBER` e soma acumulada. Python para o teste da régua e os gráficos.

---
*Construído com apoio de IA; a pergunta de negócio, as decisões e as conclusões são minhas.*
