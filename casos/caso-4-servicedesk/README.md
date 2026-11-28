# Central de Serviços da Construtora Atlântico

Trios 10, 11, 12. Caso fictício: nomes, números e textos foram criados para a disciplina.

## A organização e o problema

Construtora Atlântico, empresa fictícia com 2.500 funcionários em escritórios e canteiros de obra. Os funcionários abrem chamados de TI em texto livre no portal. Dois analistas classificam e respondem com um artigo da base de conhecimento. Metade dos chamados tem solução num artigo que já existe.

## O que o componente de modelo faz

Ler o chamado e devolver a categoria, o artigo da base de conhecimento que resolve e se o chamado precisa ser escalado. O portal mostra o artigo ao funcionário e abre o chamado na fila certa.

## Números e restrições do negócio

| Item | Valor |
|---|---|
| Volume | 6.000 chamados por mês. A base tem 12 artigos hoje; a TI planeja chegar a 3.000 artigos em dois anos. |
| Tempo de resposta exigido | O portal mostra a sugestão em até 30 segundos. |
| Custo do erro | Artigo errado faz o funcionário perder tempo e abrir outro chamado. Incidente de segurança não escalado pode expor a rede da empresa. |
| Dados pessoais e sensíveis | Nome, matrícula, nomes de pastas e de sistemas internos, relatos de incidente de segurança. |
| O que já existe | Portal de chamados, base de conhecimento com 12 artigos (arquivo base-de-conhecimento.md nesta pasta). |
| Restrições | A política de segurança proíbe enviar a provedor externo o conteúdo de chamados de segurança sem anonimização. |

## Regras da classificação

- Categoria: conta usada por outra pessoa é acesso. E-mail suspeito recebido é email.
- Artigo: o artigo da base que resolve o pedido. Se nenhum artigo resolve, use null.
- Escalar é true somente com suspeita de incidente de segurança (e-mail suspeito, conta invadida, perda de equipamento) ou impacto em mais de 10 pessoas.

## Arquivos desta pasta

- `prompt.md`: instrução de partida, simples de propósito. Copie e melhore na sua pasta de entrega.
- `campos.json`: os campos da saída e os valores aceitos. A ferramenta de medição usa este arquivo para validar a resposta.
- `entradas.jsonl`: 15 entradas de teste, uma por linha, com a resposta esperada. 5 estão marcadas como difíceis.
- `base-de-conhecimento.md`: os 12 artigos que a TI já tem e que o modelo pode precisar consultar.

Não copie entradas de teste para dentro do prompt. Exemplo copiado do teste faz a medição parecer melhor do que o sistema vai ser.
