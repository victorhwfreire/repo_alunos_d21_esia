# Prática da aula 2: Escolher o degrau mínimo

Disciplina: D2.1 Arquitetura de Aplicações com LLMs · Encontro: 28/11/2026, 9h · Professor: Victor Hugo Wanderley Freire

## Objetivo

Escolher o degrau mínimo que resolve cinco problemas curtos e o caso do trio, com o critério que impede o degrau abaixo.

## Vínculo com a aula

- conceito 1, slides 3 a 5: a escada de seis degraus, de 0 a 5;
- conceitos 2 e 3, slides 6 a 11: os seis critérios e o preço de cada degrau;
- conceitos 4 a 6, slides 12 a 20: RAG, workflow, agente e o degrau sem modelo;
- demonstração dos slides 21 e 22: a Fila Clara no degrau 0 e no degrau 1;
- prática acompanhada do slide 23: a seção 2 preenchida para a Fila Clara.

## Ponto de partida

- os cinco problemas da seção Entrada;
- o caso do trio em `casos/` e o documento com a seção 1 da aula 1;
- o modelo `modelos/documento-arquitetura.md`, seção 2;
- o que o trio escreve: a tabela dos cinco problemas e a seção 2 do documento.

## Entrada

Cinco problemas fictícios, fora dos casos da disciplina, e depois o `README.md` do caso do trio em `casos/`.

1. Uma rede de academias classifica os comentários da pesquisa mensal de satisfação em elogio, reclamação ou sugestão, com um tema: aparelhos, limpeza, professores ou horário. O relatório sai uma vez por mês, e um comentário mal classificado não muda a decisão da gerência.

2. Uma transportadora recebe 200.000 notas fiscais eletrônicas por mês, em XML no leiaute oficial, e copia o CNPJ do destinatário, o peso e o valor do frete para a cobrança.

3. A secretaria de uma universidade recebe pedidos de aproveitamento de disciplina, com o histórico escolar e as ementas cursadas. Em todo pedido, a equipe lista as disciplinas do histórico, compara cada ementa com a do curso e redige o parecer que o coordenador assina.

4. Os advogados de um escritório querem perguntar em texto livre sobre os 40.000 pareceres internos e receber a resposta com o parecer de origem. Entram cerca de 100 pareceres novos por semana.

5. No chat de uma distribuidora de energia, o cliente pergunta em texto livre sobre a própria conta, como "por que veio mais alta?". A resposta usa o consumo dos últimos 6 meses e a tarifa do cliente, que estão no sistema de faturamento.

## Saída esperada

Na pasta `entregas/trio-N/`:

- `documento-arquitetura.md`, com a seção 2 preenchida para o caso do trio;
- `aula-2/cinco-problemas.md`, com uma linha por problema: degrau mínimo e critério decisivo;
- `aula-2/registro-seu-nome.md`, um por pessoa, a partir de `exercicios/aula-2/registro.md`.

## Critério de pronto

- [ ] `cinco-problemas.md` tem os 5 problemas, cada um com o número do degrau, de 0 a 5;
- [ ] cada problema cita pelo menos 1 dos seis critérios como decisivo;
- [ ] cada problema com degrau acima de 0 diz, em uma frase, por que o degrau abaixo não resolve;
- [ ] os cinco degraus do trio foram postados no chat da aula;
- [ ] a tabela da seção 2 do documento tem as quatro linhas preenchidas;
- [ ] a seção 2 diz se alguma parte do caso sai com regra, sem modelo, e qual parte.

## Tempo estimado

52 minutos em trio, depois de 25 de prática acompanhada: 20 para os cinco problemas, 25 para a seção 2 do caso, 7 para o registro. Divisão planejada, não cronometrada.

## Passos

1. Leia os cinco problemas e marque, em cada um, os critérios que empurram para cima e os que seguram embaixo.
2. Escreva em `aula-2/cinco-problemas.md` o degrau mínimo de cada problema e o critério decisivo.
3. Poste no chat da aula os cinco degraus do trio, na ordem dos problemas.
4. Releia o README do caso e o diagrama v1 e preencha a tabela da seção 2 do documento.
5. Marque se alguma parte do caso sai com regra. Cada pessoa preenche o registro.

## Plano B

- trio com duas pessoas: uma redige e a outra confere cada degrau contra os seis critérios;
- trio sem consenso num problema: registre os dois degraus, com o critério de cada lado, e poste os dois no chat;
- sem o documento da aula 1 em mãos: preencha a seção 2 numa cópia nova do modelo e junte as duas depois;
- sem Python ou sem API: a prática não roda comando nem chama a API.

## Extensão opcional

- escreva em pseudocódigo a regra sem modelo para a parte do caso que ela resolve e liste 2 entradas de teste que ela erraria sem avisar. Não vale ponto extra.

## Pré-requisitos

- diagrama v1 e tabela de componentes da aula 1, na seção 1 do documento;
- leitura do README do caso do trio, com volume, tempo de resposta e custo do erro.

## Entrega

A prática não tem nota nem prazo. Guarde o documento e o registro: as duas atividades avaliativas de [avaliacao.md](../../avaliacao.md) partem deles.
