# Pós-venda da Loja Mandacaru

Trios 4, 5, 6. Caso fictício: nomes, números e textos foram criados para a disciplina.

## A organização e o problema

Loja Mandacaru, comércio eletrônico fictício de utilidades para casa. O chat de pós-venda recebe mensagens de clientes sobre trocas, devoluções e entregas. Hoje um robô de menu pergunta "digite 1 para troca", e 40% dos clientes digitam texto livre que o menu não entende.

## O que o componente de modelo faz

Ler a mensagem do cliente e devolver a intenção, o número do pedido e se a conversa precisa de um atendente humano. O sistema de pedidos consulta o pedido e aplica a política de troca.

## Números e restrições do negócio

| Item | Valor |
|---|---|
| Volume | 120.000 mensagens por mês, com pico de 9.000 numa segunda-feira depois de promoção. |
| Tempo de resposta exigido | Chat ao vivo: o cliente espera a primeira resposta em até 3 segundos. |
| Custo do erro | Intenção errada leva o cliente ao fluxo errado e gera nova mensagem. Ameaça de processo ou dano físico não encaminhado a um humano pode virar reclamação formal. |
| Dados pessoais e sensíveis | Nome, CPF, endereço de entrega e número do pedido. |
| O que já existe | Sistema de pedidos com API interna, política de troca codificada (7 dias após a entrega), robô de menu atual. |
| Restrições | O orçamento mensal de nuvem da área é fixo. A equipe tem dois desenvolvedores. |

## Regras da classificação

- Intenção: defeito ou item errado sem pedido explícito de dinheiro de volta é troca; pedido de dinheiro de volta é devolucao; prazo vencido é atraso; pergunta sobre a situação sem dizer que atrasou é rastreio.
- Pedido: formato MD- seguido de 5 dígitos. Se o cliente omitir o prefixo, acrescente MD-. Se houver dois números, use o do item com problema. Sem número, use null.
- precisa_humano é true somente quando a mensagem cita Procon, advogado, processo ou dano físico a uma pessoa.

## Arquivos desta pasta

- `prompt.md`: instrução de partida, simples de propósito. Copie e melhore na sua pasta de entrega.
- `campos.json`: os campos da saída e os valores aceitos. A ferramenta de medição usa este arquivo para validar a resposta.
- `entradas.jsonl`: 15 entradas de teste, uma por linha, com a resposta esperada. 5 estão marcadas como difíceis.

Não copie entradas de teste para dentro do prompt. Exemplo copiado do teste faz a medição parecer melhor do que o sistema vai ser.
