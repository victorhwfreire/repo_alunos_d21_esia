# Prática da aula 5: Projetar as falhas

Disciplina: D2.1 Arquitetura de Aplicações com LLMs · Encontro: 12/12/2026, 9h · Professor: Victor Hugo Wanderley Freire

## Objetivo

Montar a tabela de modos de falha do caso do trio e desenhar o caminho de reserva, com o que o sistema faz e o que o usuário vê em cada falha.

## Vínculo com a aula

- conceito 1, slides 3 a 5: os sete modos de falha em três grupos;
- conceitos 2 a 4, slides 6 a 14: timeout, disjuntor, caminho de reserva e humano no circuito;
- conceitos 5 e 6, slides 15 a 20: versão fixada e camada de abstração;
- demonstração dos slides 21 e 22: as mesmas falhas sem e com tratamento na Fila Clara;
- prática acompanhada do slide 23: duas linhas da tabela no caso 1.

## Ponto de partida

- o caso do trio em `casos/` e a seção 4 do documento, com o tempo de resposta do caso;
- o modelo `modelos/documento-arquitetura.md`, seção 5;
- o esqueleto `ferramenta/triagem.py`, que roda as falhas da demonstração no modo simulado;
- o que o trio escreve: a tabela de falhas, o caminho de reserva e duas frases.

## Entrada

O `README.md` do caso do trio e o documento de arquitetura com as seções 1 a 4.

## Saída esperada

Na pasta `entregas/trio-N/`:

- `documento-arquitetura.md`, com a seção 5 preenchida: tabela de falhas e caminho de reserva;
- `aula-5/registro-seu-nome.md`, um por pessoa, a partir de `exercicios/aula-5/registro.md`.

## Critério de pronto

- [ ] a tabela tem pelo menos 5 modos de falha, cada um com detecção, ação do sistema e o que o usuário vê;
- [ ] há pelo menos um modo de cada grupo: não responde, responde fora do formato e responde errado;
- [ ] um dos modos é a resposta plausível e errada, com a regra ou a pessoa que a detecta;
- [ ] o caminho de reserva termina num caminho determinístico ou numa pessoa;
- [ ] a soma de timeouts e esperas do caminho cabe no tempo de resposta do README do caso, com a conta escrita;
- [ ] o documento diz se a reserva fica no mesmo provedor do principal e qual falha ela não cobre;
- [ ] o documento cita o identificador do modelo fixado e o fato que obriga a trocá-lo.

## Tempo estimado

52 minutos em trio, depois de 25 de prática acompanhada: 7 para reler o caso e a seção 4, 30 para a tabela de falhas, 15 para o caminho de reserva e a conta do tempo. Divisão planejada, não cronometrada.

## Passos

1. Releia o README do caso e a seção 4 do documento. Anote o tempo de resposta exigido.
2. Liste pelo menos 5 modos de falha na tabela da seção 5, com um de cada grupo e a resposta plausível e errada.
3. Para cada falha, preencha como o sistema detecta, o que faz e o que o usuário vê.
4. Desenhe o caminho de reserva e some timeouts e esperas. Compare a soma com o tempo de resposta.
5. Escreva o modelo fixado, o fato que obriga a trocá-lo e se a reserva cobre a queda do provedor. Cada pessoa preenche o registro.

Comando de partida, a partir da pasta `ferramenta/`:

```text
python triagem.py "Vazamento de gás perto da bancada 4 do Laboratório!" --tratamento com --falha errada --zerar-disjuntor
```

## Plano B

- sem chave da Groq ou sem cota: o comando de partida usa o provedor simulado e não chama a API; diga no registro que é simulação;
- para uma chamada real sem a Groq: use `--provedor gemini`, com `--modelo` e `--reserva` apontando para um modelo do Google AI Studio;
- sem Python: leia as funções `sem_tratamento` e `com_tratamento` de `ferramenta/triagem.py` para ver o caminho;
- trio com duas pessoas: uma redige a tabela, a outra confere o caminho de reserva contra o tempo de resposta.

## Extensão opcional

- escreva a regra de coerência do caso como frase testável, no formato "se o texto tem X e o campo Y vem Z, a resposta vai para revisão humana", e aplique à mão nas entradas difíceis do caso. Não vale ponto extra.

## Pré-requisitos

- seção 4 do documento, com o tempo de resposta e o custo do caso, feita na aula 4;
- validação de saída em três camadas, vista na aula 1.

## Entrega

A prática não tem nota nem prazo. Guarde o documento e o registro: as duas atividades avaliativas de [avaliacao.md](../../avaliacao.md) partem deles.
