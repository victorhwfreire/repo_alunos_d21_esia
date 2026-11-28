# Atividade 1: matriz de seleção de modelo

Disciplina: D2.1 Arquitetura de Aplicações com LLMs · Individual · Peso 40% · Prazo: 09/12/2026, 23h59 · Professor: Victor Hugo Wanderley Freire

## Objetivo

Recomendar um modelo para uma tarefa escolhida por você, com critério de aceite escrito antes da medição e evidência de dois modelos.

## Vínculo com a aula

| Item | Onde apareceu |
|---|---|
| Critérios de seleção e matriz de decisão | aula 3, conceitos 1 e 6 |
| Critério de aceite como instrumento de comparação | aula 3, conceito 4, e D1.3 |
| Medição com `medir.py` em dois modelos | demonstração e [prática da aula 3](../exercicios/aula-3/README.md) |
| Benchmark público e avaliação na tarefa | aula 3, conceito 3 |

## Ponto de partida

- a ferramenta em `ferramenta/`, já usada na aula 3;
- o modelo [matriz-selecao.md](../modelos/matriz-selecao.md);
- um caso de exemplo em `casos/`, com `prompt.md`, `campos.json` e `entradas.jsonl`;
- o que você escreve: a tarefa, o critério, as entradas de teste, a matriz e a recomendação.

## Entrada

Uma tarefa de classificação ou extração em texto, diferente do caso do seu trio. Use dado fictício ou público. Não use dado do empregador nem dado pessoal real.

## Saída esperada

Um arquivo `.zip` com a pasta `atividade-1/`:

- `matriz.md`, preenchido a partir do modelo;
- `caso/`, com `prompt.md`, `campos.json` e `entradas.jsonl` da sua tarefa;
- `resultados/`, com os arquivos `.md` e `.csv` que `medir.py` gerou para os dois modelos.

## Critério de pronto

- [ ] o critério de aceite aparece em `matriz.md` com data anterior à primeira medição;
- [ ] `entradas.jsonl` tem pelo menos 10 entradas, cada uma com a resposta esperada;
- [ ] pelo menos 3 entradas estão marcadas como difíceis, com o motivo em `matriz.md`;
- [ ] `resultados/` tem uma medição de cada um dos dois modelos, com o mesmo prompt;
- [ ] a matriz tem acerto, formato válido, latência mediana e custo de 1.000 chamadas de cada modelo;
- [ ] a matriz tem uma linha de privacidade e uma de dependência de fornecedor;
- [ ] a recomendação nomeia o modelo, o motivo e 1 condição que obriga a refazer a escolha;
- [ ] todo número da matriz aparece num arquivo de `resultados/`, ou está marcado N/D com o motivo.

## Tempo estimado

2h, a carga de estudo autônomo do plano de ensino. A divisão por passo é planejada e não foi cronometrada.

## Passos

1. Escolha a tarefa e escreva o critério de aceite em `matriz.md`, com a data.
2. Escreva `campos.json` e pelo menos 10 entradas com a resposta esperada. Copie a estrutura de um caso de `casos/`.
3. Rode `medir.py` nos dois modelos, com o mesmo prompt.
4. Preencha a matriz com os números dos arquivos `.md` de `resultados/`.
5. Escreva a recomendação e a condição de revisão. Compacte a pasta e envie.

Comando de partida, a partir da pasta `ferramenta/`:

```text
python medir.py --caso ../entregas/seu-nome/atividade-1/caso --modelo openai/gpt-oss-20b --saida ../entregas/seu-nome/atividade-1/resultados
```

## Plano B

- se a Groq recusar por limite: espere o minuto seguinte e rode com `--pausa 6`;
- se a Groq não responder: use o Google AI Studio com `--provedor gemini` e informe o modelo usado;
- se nenhuma API funcionar: use as respostas gravadas da aula 3 com `--gravado` e diga na matriz que a tarefa é a do caso, não a sua.

## Extensão opcional

- rode cada modelo duas vezes com `--repeticoes 2` e comente a variação;
- teste uma cascata: modelo pequeno primeiro, grande só quando o formato falhar.

Nenhuma extensão vale ponto extra.

## Pré-requisitos

- prática da aula 3, com a ferramenta funcionando;
- critério de aceite verificável, visto na D1.3.

## Critérios da nota

| Critério | Peso |
|---|---:|
| Critério de aceite verificável e escrito antes da medição | 25% |
| Entradas de teste representam a tarefa, com casos difíceis justificados | 20% |
| Medição dos dois modelos é rastreável até os arquivos | 25% |
| Recomendação pesa qualidade, custo, latência, privacidade e dependência | 20% |
| Condição de revisão da escolha é concreta | 10% |

## Entrega

Envie `atividade-1.zip` na tarefa "Atividade 1: matriz de seleção de modelo" do Moodle da disciplina, até 09/12/2026, 23h59.
