# Prática da aula 3: Medir dois modelos

Disciplina: D2.1 Arquitetura de Aplicações com LLMs · Encontro: 28/11/2026, 14h · Professor: Victor Hugo Wanderley Freire

## Objetivo

Escolher o modelo do caso do trio por medição: critério de aceite escrito antes, as 15 entradas em dois modelos de tamanhos diferentes e a matriz de decisão da seção 3.

## Vínculo com a aula

- conceitos 1 e 2, slides 3 a 8: critérios de seleção, restrições do caso e lugar de execução;
- conceitos 3 e 4, slides 9 a 14: avaliação na própria tarefa e critério de aceite como instrumento de comparação;
- conceitos 5 e 6, slides 15 a 20: cascata, dependência de fornecedor e condição de revisão;
- demonstração dos slides 21 e 22: a Fila Clara medida no gpt-oss-20b e no gpt-oss-120b;
- prática acompanhada do slide 23: duas linhas do critério do caso 2.

## Ponto de partida

- o caso do trio em `casos/`, com `prompt.md`, `campos.json` e as 15 entradas de `entradas.jsonl`;
- a ferramenta `ferramenta/medir.py` e a tabela de preços `ferramenta/precos.json`;
- o documento do trio em `entregas/trio-N/`, com as seções 1 e 2;
- o que o trio escreve: o critério, a tabela da seção 3 e a decisão.

## Entrada

O `README.md` do caso, com volume, tempo de resposta exigido, custo do erro e dados sensíveis, e as 15 entradas de teste.

## Saída esperada

Na pasta `entregas/trio-N/`:

- `documento-arquitetura.md`, com a seção 3 preenchida: critério com data, tabela dos dois modelos e decisão;
- `aula-3/resultados/`, com os arquivos `.md`, `.csv` e `.jsonl` das duas medições;
- `aula-3/registro-seu-nome.md`, um por pessoa, a partir de `exercicios/aula-3/registro.md`.

## Critério de pronto

- [ ] o critério de aceite está na seção 3, com data e hora anteriores à primeira medição;
- [ ] o critério diz o acerto mínimo, os campos que contam e a latência máxima que o caso aceita;
- [ ] `aula-3/resultados/` tem uma medição de cada modelo, com a mesma versão de prompt no resumo;
- [ ] a tabela tem acerto, acerto nas difíceis, formato válido, latência mediana e custo de 1.000 chamadas dos dois modelos;
- [ ] cada número da tabela aparece num arquivo de `resultados/` ou está marcado N/D com o motivo;
- [ ] as linhas de privacidade e de dependência de fornecedor estão preenchidas;
- [ ] a decisão nomeia o modelo, diz se ele passa no critério e cita 1 condição que reabre a decisão.

## Tempo estimado

52 minutos em trio, depois de 25 de prática acompanhada: 10 para o critério, 15 para as duas medições, 15 para a tabela e 12 para a decisão. Cada medição de 15 entradas leva cerca de 1 minuto, pela pausa de 3 s entre chamadas. Divisão planejada, não cronometrada.

## Passos

1. Leia no README do caso o tempo de resposta exigido e o custo do erro. Escreva o critério na seção 3, com data e hora.
2. Na pasta `ferramenta/`, rode `medir.py` no `openai/gpt-oss-20b` e depois no `openai/gpt-oss-120b`, com o mesmo caso.
3. Copie os arquivos das duas medições de `ferramenta/resultados/` para `entregas/trio-N/aula-3/resultados/`.
4. Preencha a tabela da seção 3 com os números dos dois arquivos `.md` e marque passa ou não passa em cada linha do critério.
5. Escreva a decisão, a privacidade, a dependência e a condição de revisão. Cada pessoa preenche o registro.

Comando de partida, a partir da pasta `ferramenta/`:

```text
python medir.py --caso ../casos/<pasta-do-caso> --modelo openai/gpt-oss-20b
python medir.py --caso ../casos/<pasta-do-caso> --modelo openai/gpt-oss-120b
```

## Plano B

- erro 429 repetido: espere 1 minuto e rode de novo com `--pausa 6`; se persistir, use `--limite 8` nos dois modelos e registre a amostra menor;
- sem chave da Groq: use o Google AI Studio com `--provedor gemini` e dois modelos de tamanhos diferentes, com o nome que o console mostra;
- sem Python: outra pessoa do trio roda, e você confere o `.md` gerado;
- nenhuma API responde: use as respostas gravadas com `--gravado ../gravacoes/<arquivo>.jsonl` e registre a origem; com a pasta vazia, marque N/D com o motivo e deixe a decisão pendente da medição;
- trio com duas pessoas: uma opera a ferramenta, a outra redige e confere.

## Extensão opcional

- rode o modelo escolhido com `--repeticoes 2` e anote quantas entradas mudaram de resposta;
- conte as entradas em que o modelo pequeno falhou no formato e estime quantas subiriam numa cascata. Não vale ponto extra.

## Pré-requisitos

- critério de aceite verificável, visto na D1.3;
- ferramenta funcionando pelo guia do ambiente, com a medição real de 3 entradas;
- seções 1 e 2 do documento do trio, das aulas 1 e 2.

## Entrega

A prática não tem nota nem prazo. Guarde o documento e o registro: as duas atividades avaliativas de [avaliacao.md](../../avaliacao.md) partem deles.
