# Ouvidoria de Vila Serena

Trios 1, 2, 3. Caso fictício: nomes, números e textos foram criados para a disciplina.

## A organização e o problema

Prefeitura de Vila Serena, cidade fictícia com 180 mil habitantes. A ouvidoria recebe manifestações pelo site e pelo WhatsApp. Três servidores leem cada texto e encaminham para a secretaria responsável. Hoje o encaminhamento leva em média 4 dias, e uma manifestação urgente espera na mesma fila das outras.

## O que o componente de modelo faz

Ler o texto da manifestação e devolver o tipo, a secretaria de destino e se o caso é urgente. O sistema da ouvidoria abre o protocolo com esses três campos.

## Números e restrições do negócio

| Item | Valor |
|---|---|
| Volume | 9.000 manifestações por mês, com pico de 600 num dia depois de chuva forte. |
| Tempo de resposta exigido | O cidadão não espera na tela: o protocolo pode ser classificado em até 1 hora. Um caso urgente precisa chegar à secretaria em até 15 minutos. |
| Custo do erro | Um caso urgente classificado como não urgente pode atrasar socorro. Um destino errado custa um reencaminhamento manual, de cerca de 1 dia. |
| Dados pessoais e sensíveis | Nome, CPF, endereço, dados de saúde (dado pessoal sensível na LGPD) e denúncias com identidade do denunciante. |
| O que já existe | Sistema de protocolo da prefeitura, com cadastro do cidadão. Não existe classificação automática hoje. |
| Restrições | A prefeitura não tem servidor com GPU. Contrato com provedor externo exige parecer do encarregado de dados. |

## Regras da classificação

- Tipo: relato de problema que já existe é reclamacao; pedido de serviço novo é solicitacao; pergunta é informacao; texto sem manifestação identificável é invalida.
- Secretaria: a dona do equipamento ou do serviço. Escola é educacao; posto de saúde é saude; via pública, iluminação e alvará são obras; ônibus e semáforo são transporte; poda, lixo e coleta são meio_ambiente; o resto é outra.
- Urgente é true somente quando o texto relata falta de medicamento ou de atendimento de saúde em curso, risco elétrico, acidente já ocorrido, risco de desabamento ou violência contra pessoa.

## Arquivos desta pasta

- `prompt.md`: instrução de partida, simples de propósito. Copie e melhore na sua pasta de entrega.
- `campos.json`: os campos da saída e os valores aceitos. A ferramenta de medição usa este arquivo para validar a resposta.
- `entradas.jsonl`: 15 entradas de teste, uma por linha, com a resposta esperada. 6 estão marcadas como difíceis.

Não copie entradas de teste para dentro do prompt. Exemplo copiado do teste faz a medição parecer melhor do que o sistema vai ser.
