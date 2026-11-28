# Prática da aula 4: Estimar custo e latência

Disciplina: D2.1 Arquitetura de Aplicações com LLMs · Encontro: 11/12/2026, 19h · Professor: Victor Hugo Wanderley Freire

## Objetivo

Estimar o custo mensal e a latência de ponta a ponta da arquitetura do trio para o volume do README, aplicar duas otimizações e declarar o efeito de cada uma na qualidade.

## Vínculo com a aula

- conceitos 1 e 2, slides 3 a 8: custo da chamada, chamadas por requisição e volume;
- conceitos 3 e 4, slides 9 a 14: latência percebida e orçamento de latência;
- conceitos 5 e 6, slides 15 a 20: cache, redução de contexto, cascata, lote e efeito na qualidade;
- demonstração dos slides 21 e 22: a conta da Fila Clara sem e com otimizações;
- prática acompanhada do slide 23: a primeira linha da seção 4 no caso 2.

## Ponto de partida

- a seção 3 do documento do trio e o `.md` da medição da aula 3, em `ferramenta/resultados/`;
- a calculadora `apoio/calculadora.html`, que abre no navegador;
- o modelo `modelos/documento-arquitetura.md`, seção 4;
- o que o trio escreve: a tabela da seção 4, a conta e o efeito de cada otimização.

## Entrada

O volume e o tempo de resposta exigido no `README.md` do caso do trio, e a medição da aula 3.

## Saída esperada

Na pasta `entregas/trio-N/`:

- `documento-arquitetura.md`, com a seção 4 preenchida: tabela, conta e efeito na qualidade;
- `aula-4/registro-seu-nome.md`, um por pessoa, a partir de `exercicios/aula-4/registro.md`.

## Critério de pronto

- [ ] a seção 4 tem o volume mensal do README e o número de chamadas ao modelo por requisição;
- [ ] o custo mensal da arquitetura atual vem com a conta: tokens, preço, chamadas e volume;
- [ ] a latência de ponta a ponta diz se as chamadas estão em série ou em paralelo e é comparada com o tempo do README;
- [ ] há duas otimizações, cada uma com custo mensal e latência recalculados;
- [ ] cada otimização tem o efeito na qualidade com número medido, ou a marca "não medido" e a medição que falta;
- [ ] cada número cita a origem: arquivo de `resultados/`, gravação, outro trio ou exemplo hipotético.

## Tempo estimado

42 minutos em trio, depois de 25 de prática acompanhada: 5 para abrir a medição e a calculadora, 12 para a arquitetura atual, 15 para as duas otimizações, 10 para o efeito na qualidade. Divisão planejada, não cronometrada.

## Passos

1. Abra o `.md` da medição da aula 3 e anote os tokens médios de entrada e de saída e a latência mediana do modelo da seção 3.
2. Abra `apoio/calculadora.html`, escolha o modelo, preencha esses números, as chamadas por requisição e o volume do README, e calcule.
3. Copie a linha Atual para a tabela da seção 4, com a conta, e compare a latência com o tempo do README.
4. Escolha duas otimizações dos slides 15 a 20, preencha uma por vez na calculadora e copie cada resultado.
5. Escreva o efeito de cada otimização na qualidade. Cada pessoa preenche o registro.

## Plano B

- sem medição da aula 3: use a medição de outro trio do mesmo caso ou uma gravação de `gravacoes/`, com `--gravado`, e escreva a origem de cada número;
- sem medição nem gravação do caso: use tokens e latência como exemplo hipotético, marcado assim na tabela;
- sem navegador para a calculadora: faça a conta à mão, tokens × preço ÷ 1.000.000 × chamadas × volume;
- trio com duas pessoas: uma preenche a calculadora, a outra escreve a seção e confere a conta.

## Extensão opcional

- meça uma das duas otimizações nas entradas do caso com `medir.py`, por exemplo com `--esforco low` ou com o modelo menor, e troque o efeito declarado pelo efeito medido. Não vale ponto extra.

## Pré-requisitos

- medição da aula 3, com tokens médios e latência mediana do modelo escolhido;
- leitura do volume e do tempo de resposta no README do caso.

## Entrega

A prática não tem nota nem prazo. Guarde o documento e o registro: as duas atividades avaliativas de [avaliacao.md](../../avaliacao.md) partem deles.
