# Sinistros da Rota Segura

Trios 13, 14. Caso fictício: nomes, números e textos foram criados para a disciplina.

## A organização e o problema

Rota Segura, seguradora fictícia de automóveis com 300 mil apólices. O segurado relata o sinistro em texto livre no aplicativo. Um atendente lê o relato, classifica o tipo e verifica se há terceiros ou feridos antes de abrir o processo. No fim de semana a fila passa de 6 horas.

## O que o componente de modelo faz

Ler o relato e devolver o tipo de sinistro, se há terceiros envolvidos e se há feridos. O sistema de sinistros abre o processo e, com feridos, aciona a central de assistência.

## Números e restrições do negócio

| Item | Valor |
|---|---|
| Volume | 25.000 relatos por mês, com pico de 2.000 num dia de chuva forte. |
| Tempo de resposta exigido | O aplicativo confirma a abertura em até 5 segundos. O acionamento por feridos precisa acontecer em até 1 minuto. |
| Custo do erro | Ferido não detectado atrasa a assistência. Tipo errado (roubo no lugar de furto) muda a cobertura e gera disputa. |
| Dados pessoais e sensíveis | Nome, CPF, placa, localização do evento, relato de lesão (dado de saúde). |
| O que já existe | Aplicativo do segurado, sistema de sinistros, central de assistência 24h. |
| Restrições | A Susep exige guardar a trilha de decisão de cada sinistro por 5 anos. |

## Regras da classificação

- Tipo: roubo tem violência ou ameaça; furto não tem. Quando há furto ou roubo, o tipo é furto ou roubo, mesmo com vidro quebrado. Pergunta sobre a apólice é outro.
- Terceiros é true quando o relato cita outro veículo, pessoa atingida ou bem de outra pessoa danificado no evento. Assaltante não conta como terceiro.
- Feridos é true quando alguém precisou ou pode precisar de atendimento médico.

## Arquivos desta pasta

- `prompt.md`: instrução de partida, simples de propósito. Copie e melhore na sua pasta de entrega.
- `campos.json`: os campos da saída e os valores aceitos. A ferramenta de medição usa este arquivo para validar a resposta.
- `entradas.jsonl`: 15 entradas de teste, uma por linha, com a resposta esperada. 7 estão marcadas como difíceis.

Não copie entradas de teste para dentro do prompt. Exemplo copiado do teste faz a medição parecer melhor do que o sistema vai ser.
