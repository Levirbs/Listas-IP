# Questão A - Doação

## Descrição do Problema

No universo de Minecraft, Tantan construiu três vilas (Hogsmeade, Kakariko e Solitude) e acumulou diversos packs de ferro durante suas minerações. Para ser justo, ele decidiu distribuir igualmente esses recursos entre as três vilas, descartando qualquer quantidade que não pudesse ser dividida de forma exata.

O desafio requer calcular:
1. Quantos packs de ferro cada vila receberá
2. Quantos packs precisarão ser descartados para garantir uma divisão equitativa

Por exemplo, com 20 packs no total, cada vila recebe 6 packs (18 no total) e 2 packs são descartados. Com 3 packs, cada vila recebe 1 pack e nenhum é descartado.

Para detalhes completos do problema, consulte o arquivo PDF do enunciado.

## Solução

A solução utiliza conceitos básicos de divisão inteira e resto da divisão:

1. Lemos a quantidade total de packs de ferro (P)
2. Calculamos quantos packs cada vila receberá usando a divisão inteira de P por 3
3. Calculamos quantos packs serão descartados usando o resto da divisão de P por 3

A implementação é simples e direta, demonstrando o uso eficiente de operações aritméticas básicas em Python.
