# Triagem da Fila Clara (caso das demonstrações)

Caso das demonstrações do professor. Caso fictício: nomes, números e textos foram criados para a disciplina.

## A organização e o problema

Fila Clara, o mesmo caso fictício das disciplinas anteriores: chamados internos de dois departamentos, Oficina e Laboratório. Os chamados chegam por formulário de texto livre. Hoje uma pessoa lê o texto e preenche departamento, impacto e urgência. A prioridade sai da regra R1, que já existe no sistema.

## O que o componente de modelo faz

Ler o texto do chamado e devolver departamento, impacto e urgência. A aplicação calcula a prioridade pela regra R1, fora do modelo.

## Números e restrições do negócio

| Item | Valor |
|---|---|
| Volume | 3.000 chamados por mês. |
| Tempo de resposta exigido | O formulário confirma o registro na hora; a prioridade pode aparecer em até 1 minuto. |
| Custo do erro | Um chamado de risco classificado com prioridade baixa espera na fila errada. |
| Dados pessoais e sensíveis | Nome do solicitante e local de trabalho. |
| O que já existe | Sistema de chamados da Fila Clara, com as regras R1 (prioridade), R2 (estados) e R3 (visibilidade). |
| Restrições | Caso usado pelo professor nas demonstrações. Os trios trabalham nos casos 1 a 5. |

## Regras da classificação

- Departamento: onde o problema acontece. Área comum, como a sala de reunião, é outro.
- Impacto: 3 quando para o trabalho de um departamento inteiro ou há risco à segurança; 2 quando afeta uma equipe ou um equipamento compartilhado; 1 quando afeta uma pessoa.
- Urgência: 3 quando precisa de solução hoje ou há risco; 2 quando precisa nesta semana; 1 quando não há prazo.
- R1, aplicada pela aplicação: soma de impacto e urgência; 5 ou 6 é alta, 3 ou 4 é media, 2 é baixa.

## Arquivos desta pasta

- `prompt.md`: instrução de partida, simples de propósito. Copie e melhore na sua pasta de entrega.
- `campos.json`: os campos da saída e os valores aceitos. A ferramenta de medição usa este arquivo para validar a resposta.
- `entradas.jsonl`: 15 entradas de teste, uma por linha, com a resposta esperada. 6 estão marcadas como difíceis.
- `regra.py`: regra sem modelo, o degrau 0. Rode com `python medir.py --caso ../casos/fila-clara --provedor regra`.

Não copie entradas de teste para dentro do prompt. Exemplo copiado do teste faz a medição parecer melhor do que o sistema vai ser.
