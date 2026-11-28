# Atividade 2: documento de arquitetura e ADR

Disciplina: D2.1 Arquitetura de Aplicações com LLMs · Trio e individual · Peso 60% · Prazo: 17/12/2026, 23h59 · Professor: Victor Hugo Wanderley Freire

## Objetivo

Entregar o documento de arquitetura do caso do trio, revisado por outro trio, e um ADR individual que defende uma decisão do documento.

## Vínculo com a aula

| Seção | Aula | Onde apareceu |
|---|---|---|
| 1. Componentes | 1 | conceitos 1 a 6 e [prática da aula 1](../exercicios/aula-1/README.md) |
| 2. Degrau escolhido | 2 | escada de decisão e [prática da aula 2](../exercicios/aula-2/README.md) |
| 3. Modelo e provedor | 3 | medição em dois modelos e [prática da aula 3](../exercicios/aula-3/README.md) |
| 4. Custo e latência | 4 | modelo de custo, calculadora e [prática da aula 4](../exercicios/aula-4/README.md) |
| 5. Falhas | 5 | demonstração do esqueleto e [prática da aula 5](../exercicios/aula-5/README.md) |
| 6. Privacidade e rastreabilidade | 6 | conceitos 1 a 4 e [prática da aula 6](../exercicios/aula-6/README.md) |
| ADR individual | 6 | conceito 5 e modelo [adr.md](../modelos/adr.md) |

## Ponto de partida

- o documento do trio, com as seções 1 a 6 escritas nas práticas;
- a revisão do outro trio, feita na aula 6 com o [checklist](../modelos/checklist-revisao.md);
- o modelo [adr.md](../modelos/adr.md);
- o que o trio escreve: os ajustes pedidos na revisão; o que cada pessoa escreve: o próprio ADR.

## Entrada

O caso do trio em `casos/` e os arquivos que o trio guardou nas práticas.

## Saída esperada

Do trio, um arquivo `atividade-2-trio-N.zip` com:

- `documento-arquitetura.md`, com as seis seções, no máximo 6 páginas de texto principal;
- `revisao.md`, com o checklist preenchido pelo outro trio e a resposta do seu trio a cada item;
- `evidencias/`, com as medições da aula 3 e a estimativa da aula 4.

De cada pessoa, um arquivo `adr-seu-nome.md`, com no máximo 1 página.

## Critério de pronto

- [ ] o documento tem as seis seções do modelo, preenchidas;
- [ ] o diagrama mostra onde o modelo entra, o que chega até ele, o que sai e quem valida a saída;
- [ ] a seção 2 diz por que o degrau abaixo não resolve;
- [ ] a seção 3 cita a medição dos dois modelos, com o arquivo de origem;
- [ ] a seção 4 tem custo mensal e latência de ponta a ponta, com a conta;
- [ ] a seção 4 declara o efeito de cada otimização na qualidade, ou diz que não foi medido;
- [ ] a seção 5 tem pelo menos 5 modos de falha, cada um com detecção, ação do sistema e o que o usuário vê;
- [ ] a seção 6 diz para onde vai cada dado sensível e o que cada chamada registra;
- [ ] `revisao.md` responde a cada item do checklist do outro trio;
- [ ] cada ADR tem contexto, decisão, alternativas, consequências, versão do modelo e condição de revisão.

## Tempo estimado

2h por pessoa, a carga de estudo autônomo do plano de ensino: 1h20 para os ajustes do documento em trio e 40min para o ADR. A divisão é planejada e não foi cronometrada.

## Passos

1. Leia a revisão do outro trio e decida o que muda.
2. Ajuste as seções e responda cada item em `revisao.md`.
3. Confira que cada número do documento aparece em `evidencias/`.
4. Cada pessoa escolhe uma decisão do documento e escreve o ADR. Duas pessoas do trio não podem escolher a mesma decisão.
5. O trio envia o `.zip`; cada pessoa envia o próprio ADR.

## Plano B

- sem revisão de outro trio na aula 6: peça a revisão a um trio de outro caso até 14/12 e registre a data;
- sem medição real na aula 3: use as respostas gravadas e diga a origem em cada número;
- integrante sem contato com o trio: a pessoa entrega só o ADR, e o trio registra a ausência em `revisao.md`.

## Extensão opcional

- desenhe a arquitetura alternativa que o trio descartou e compare custo e falhas;
- rode o esqueleto `ferramenta/triagem.py` na Fila Clara com as falhas da sua seção 5 e compare o caminho que ele seguiu com o do seu desenho.

Nenhuma extensão vale ponto extra.

## Pré-requisitos

- práticas das aulas 1 a 6, com o documento guardado;
- formato de ADR, visto em Desenvolvimento Assistido por IA e retomado na aula 6.

## Critérios da nota

Documento do trio (70% da Atividade 2):

| Critério | Peso |
|---|---:|
| Degrau de abordagem justificado pelo problema | 15% |
| Modelo escolhido por medição na tarefa | 15% |
| Números de custo e latência que fecham com a conta | 15% |
| Falhas tratadas com caminho definido | 15% |
| Destino do dado sensível e registro declarados | 10% |

ADR individual (30% da Atividade 2):

| Critério | Peso |
|---|---:|
| Decisão com alternativas reais, incluindo modelos | 15% |
| Consequências e condição de revisão concretas | 15% |

## Entrega

O trio envia o `.zip` na tarefa "Atividade 2: documento do trio" e cada pessoa envia o ADR na tarefa "Atividade 2: ADR individual", no Moodle, até 17/12/2026, 23h59.
