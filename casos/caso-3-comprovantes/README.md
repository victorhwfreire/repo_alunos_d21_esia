# Comprovantes da Cooperativa Sertão Crédito

Trios 7, 8, 9. Caso fictício: nomes, números e textos foram criados para a disciplina.

## A organização e o problema

Sertão Crédito, cooperativa de crédito fictícia com 60 mil associados. Associados enviam pelo WhatsApp o comprovante de pagamento de parcelas. Um OCR já transforma a imagem em texto. Uma equipe de 5 pessoas lê o texto e dá baixa na parcela, com 2 dias de atraso.

## O que o componente de modelo faz

Ler o texto do comprovante e devolver o tipo de pagamento, o valor pago e a data da operação. O sistema de cobrança confere o valor com a parcela em aberto e dá a baixa.

## Números e restrições do negócio

| Item | Valor |
|---|---|
| Volume | 40.000 comprovantes por mês, concentrados nos dias 5 a 10. |
| Tempo de resposta exigido | Assíncrono: a baixa pode acontecer em até 10 minutos depois do envio. |
| Custo do erro | Baixa com valor errado gera cobrança indevida ou perda. Por regra interna, diferença acima de R$ 1,00 entre o valor lido e a parcela vai para conferência humana. |
| Dados pessoais e sensíveis | Nome, CPF, dados bancários e valores de pagamento (sigilo bancário). |
| O que já existe | OCR em produção, sistema de cobrança com a parcela em aberto de cada associado. |
| Restrições | A cooperativa segue normas do Banco Central sobre terceirização de processamento. A diretoria pergunta se o dado pode sair do país. |

## Regras da classificação

- Tipo: agendamento ainda não é pagamento e recebe o tipo agendamento. Sem tipo identificável, use desconhecido.
- Valor: o valor efetivamente pago, com juros quando houver, em reais e com ponto decimal. Sem valor, use null.
- Data: a data da operação no formato AAAA-MM-DD, não a data de crédito nem o vencimento. Se faltar o ano, use o ano de recebido_em. "Ontem" e "hoje" contam a partir de recebido_em. Sem data, use null.

## Arquivos desta pasta

- `prompt.md`: instrução de partida, simples de propósito. Copie e melhore na sua pasta de entrega.
- `campos.json`: os campos da saída e os valores aceitos. A ferramenta de medição usa este arquivo para validar a resposta.
- `entradas.jsonl`: 15 entradas de teste, uma por linha, com a resposta esperada. 8 estão marcadas como difíceis.

Não copie entradas de teste para dentro do prompt. Exemplo copiado do teste faz a medição parecer melhor do que o sistema vai ser.
