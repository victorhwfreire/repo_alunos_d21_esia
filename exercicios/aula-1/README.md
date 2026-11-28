# Prática da aula 1: Desenhar os componentes do caso

Disciplina: D2.1 Arquitetura de Aplicações com LLMs · Encontro: 27/11/2026, 19h · Professor: Victor Hugo Wanderley Freire

## Objetivo

Desenhar a versão 1 da arquitetura do caso do trio, marcando onde o modelo entra, o que chega até ele, o que sai e quem valida o que sai.

## Vínculo com a aula

- conceitos 1 a 6, slides 3 a 20: as sete caixas, a fronteira entre regra e modelo e a validação;
- demonstração dos slides 21 e 22: a triagem da Fila Clara sem e com validação;
- prática acompanhada do slide 23: as duas primeiras linhas da tabela no caso 4.

## Ponto de partida

- o caso do trio em `casos/`, com o README e as entradas de teste;
- o modelo `modelos/documento-arquitetura.md`, seção 1;
- o esqueleto `ferramenta/triagem.py`, como exemplo de componentes;
- o que o trio escreve: diagrama, tabela de componentes e duas frases.

## Entrada

O `README.md` do caso do trio em `casos/`.

## Saída esperada

Na pasta `entregas/trio-N/`:

- `documento-arquitetura.md`, com a seção 1 preenchida: diagrama e tabela;
- `aula-1/registro-seu-nome.md`, um por pessoa, a partir de `exercicios/aula-1/registro.md`.

## Critério de pronto

- [ ] o diagrama tem os sete componentes: interface, aplicação, montagem de contexto, chamada ao modelo, validação, armazenamento e registro;
- [ ] cada linha da tabela diz o que o componente recebe, o que entrega e quem valida a saída;
- [ ] cada componente está marcado como regra ou modelo;
- [ ] há uma caixa de validação entre o modelo e o armazenamento;
- [ ] o documento cita a propriedade do modelo que mais pesa no caso, com o motivo;
- [ ] o documento lista quem consome a saída do modelo.

## Tempo estimado

42 minutos em trio, depois de 25 de prática acompanhada: 10 para ler o caso, 25 para o diagrama e a tabela, 7 para as duas frases. Divisão planejada, não cronometrada.

## Passos

1. Leia o README do caso e marque o que o modelo recebe e o que o sistema faz com a saída.
2. Copie `modelos/documento-arquitetura.md` para `entregas/trio-N/` e preencha a tabela da seção 1.
3. Desenhe o diagrama: imagem, bloco Mermaid ou a própria tabela.
4. Marque cada componente como regra ou modelo e confira que a validação vem antes do armazenamento.
5. Escreva a propriedade que mais pesa e quem consome a saída. Cada pessoa preenche o registro.

Comando de partida, a partir da pasta `ferramenta/`:

```text
python triagem.py "Vazamento de gás perto da bancada 4 do Laboratório!" --tratamento com --zerar-disjuntor
```

## Plano B

- sem ferramenta de desenho: use a tabela da seção 1 como diagrama;
- sem Python: leia `ferramenta/triagem.py` para ver as caixas, sem rodar;
- trio com duas pessoas: uma redige e opera, a outra confere.

## Extensão opcional

- desenhe uma versão 2 com um serviço no meio da chamada e liste o que ela acrescenta de manutenção. Não vale ponto extra.

## Pré-requisitos

- saída estruturada e critério de aceite, vistos na D1.3;
- leitura do README do caso do trio.

## Entrega

A prática não tem nota nem prazo. Guarde o documento e o registro: as duas atividades avaliativas de [avaliacao.md](../../avaliacao.md) partem deles.
