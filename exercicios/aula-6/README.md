# Prática da aula 6: Fechar e revisar o documento

Disciplina: D2.1 Arquitetura de Aplicações com LLMs · Encontro: 12/12/2026, 14h · Professor: Victor Hugo Wanderley Freire

## Objetivo

Fechar a seção 6 do documento de arquitetura do trio, com o destino de cada dado sensível e o que cada chamada registra, e revisar o documento de outro trio com o checklist.

## Vínculo com a aula

- conceitos 1 a 3, slides 3 a 11: destino do dado, ponto de minimização e escolha entre local e API;
- conceito 4, slides 12 a 14: o que cada chamada registra;
- conceitos 5 e 6, slides 15 a 20: ADR com modelo e revisão entre trios;
- demonstração dos slides 21 e 22: o registro da triagem com e sem o texto da entrada;
- prática acompanhada do slide 23: duas linhas da seção 6 para a Fila Clara.

## Ponto de partida

- o documento do trio em `entregas/trio-N/`, com as seções 1 a 5;
- o README do caso, com a linha de dados pessoais e sensíveis e as restrições;
- o checklist `modelos/checklist-revisao.md` e o modelo `modelos/adr.md`;
- o que o trio escreve: a seção 6, a revisão do documento do trio par e as respostas à revisão recebida.

## Entrada

O documento do trio, com as seções 1 a 5, e o `README.md` do caso em `casos/`.

## Saída esperada

Na pasta `entregas/trio-N/`:

- `documento-arquitetura.md`, com a seção 6 preenchida: tabela de dados e lista do que cada chamada registra;
- `revisao.md`, com o checklist preenchido pelo trio par e a resposta do trio a cada item marcado não;
- `aula-6/registro-seu-nome.md`, um por pessoa, a partir de `exercicios/aula-6/registro.md`.

## Critério de pronto

- [ ] a tabela da seção 6 tem uma linha para cada dado pessoal ou sensível listado no README do caso;
- [ ] cada linha diz se o dado sai da organização, para onde vai, quem o retém, até quando e onde é cortado;
- [ ] prazo de retenção desconhecido aparece como N/D, com quem precisa informar;
- [ ] a seção 6 diz se a chamada vai por API, roda local ou separa a parte sensível, com o motivo;
- [ ] a lista do registro tem identificador, modelo e versão, versão do prompt, parâmetros, tokens e latência, e diz se o texto da entrada fica guardado;
- [ ] o checklist que o trio preencheu sobre o documento do par tem sim ou não e evidência ou lacuna nos 8 itens;
- [ ] cada registro individual nomeia a decisão do ADR e uma condição de revisão observável.

## Tempo estimado

52 minutos em trio, depois de 25 de prática acompanhada: 15 para a seção 6, 20 para revisar o documento do trio par, 12 para responder à revisão recebida, 5 para o registro individual. Divisão planejada, não cronometrada.

## Passos

1. Liste os dados pessoais e sensíveis do README do caso e preencha uma linha da tabela da seção 6 para cada um.
2. Escreva abaixo da tabela onde a chamada roda e a lista do que cada chamada registra. Use a linha de `ferramenta/resultados/registro.jsonl` como exemplo de campos.
3. Envie o documento ao trio par que o professor indicar e receba o documento dele.
4. Copie `modelos/checklist-revisao.md`, preencha os 8 itens sobre o documento recebido e devolva ao trio par.
5. Salve a revisão recebida como `revisao.md` e responda cada item marcado não. Cada pessoa preenche o registro.

Comando de partida, a partir da pasta `ferramenta/`:

```text
python triagem.py "Aqui é o Jonas Prado, da bancada 3 da Oficina: o fio da serra está desencapado e soltando faísca." --zerar-disjuntor
```

## Plano B

- sem chave ou sem cota na Groq: o comando de partida já usa o provedor simulado, que não chama a API;
- sem Python: leia a função `main` de `ferramenta/triagem.py`, que monta a linha do registro, e use os campos dela;
- trio par ausente: revise o documento que o professor indicar; sem revisão em aula, siga o plano B da Atividade 2;
- prazo de retenção do provedor desconhecido: escreva N/D e quem precisa informar;
- trio com duas pessoas: uma redige a seção 6, a outra revisa o documento do trio par.

## Extensão opcional

- desenhe a arquitetura com processamento local para o dado mais sensível do caso e liste o que ela acrescenta de máquina e operação. Não vale ponto extra.

## Pré-requisitos

- seções 1 a 5 do documento do trio, das aulas 1 a 5;
- formato de ADR, visto em Desenvolvimento Assistido por IA;
- leitura da linha de dados pessoais e sensíveis do README do caso.

## Entrega

A prática não tem nota nem prazo. Guarde o documento e o registro: as duas atividades avaliativas de [avaliacao.md](../../avaliacao.md) partem deles.
