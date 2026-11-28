# Documento de arquitetura · [caso] · trio [N]

Integrantes: [nomes] · Versão: [aula em que foi atualizado] · Data: [data]

## 1. Componentes (aula 1)

Diagrama: [cole a imagem ou um bloco Mermaid]

| Componente | Recebe | Entrega | Lógica: determinística ou modelo? | Quem valida o que sai |
|---|---|---|---|---|
|  |  |  |  |  |

O que o modelo impõe ao resto do sistema neste caso: [resposta que varia, latência, custo, falha parcial, saída a validar]

## 2. Degrau escolhido (aula 2)

| Pergunta | Resposta |
|---|---|
| Degrau escolhido |  |
| Por que o degrau abaixo não resolve |  |
| O que o degrau acima acrescentaria de custo, latência e falha |  |
| Critério decisivo (variabilidade, verificabilidade, custo do erro, conhecimento externo, volume, latência) |  |

## 3. Modelo e provedor (aula 3)

Critério de aceite, escrito em [data], antes da medição: [critério]

| Medida | Modelo A: [nome] | Modelo B: [nome] |
|---|---|---|
| Acerto |  |  |
| Acerto nas difíceis |  |  |
| Formato válido |  |  |
| Latência mediana (s) |  |  |
| Custo de 1.000 chamadas (USD) |  |  |
| Privacidade: para onde vai o dado |  |  |
| Dependência de fornecedor |  |  |

Decisão: [modelo e motivo] · Arquivos de origem: [nomes] · Condição que reabre a decisão: [condição]

## 4. Custo e latência (aula 4)

Volume mensal: [número] · Chamadas ao modelo por requisição: [número]

| Cenário | Custo por requisição | Custo mensal | Latência de ponta a ponta | Efeito na qualidade |
|---|---|---|---|---|
| Arquitetura atual |  |  |  | referência |
| Otimização 1: [nome] |  |  |  |  |
| Otimização 2: [nome] |  |  |  |  |

Conta: [mostre a conta ou anexe a captura da calculadora]

## 5. Falhas (aula 5)

| Falha | Como o sistema detecta | O que o sistema faz | O que o usuário vê |
|---|---|---|---|
|  |  |  |  |

Caminho de reserva: [principal → reserva → determinístico → humano]

## 6. Privacidade e rastreabilidade (aula 6)

| Dado | Sai da organização? | Para onde | Quem retém e por quanto tempo | Onde minimiza |
|---|---|---|---|---|
|  |  |  |  |  |

Cada chamada registra: [modelo e versão, versão do prompt, parâmetros, custo, latência, identificador, outros]
