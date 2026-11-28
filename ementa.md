# Plano de ensino: D2.1

**Arquitetura de Aplicações com LLMs** · Pós-Graduação Lato Sensu em Engenharia de Software e IA · CESAR School · Turma 01, 2026.2.

## 1. Identificação

| Campo | Definição |
|---|---|
| Professor | Victor Hugo Wanderley Freire |
| Lugar no curso | Primeira disciplina do Módulo 2 |
| Carga horária | 24h: 18h ao vivo e 6h de estudo autônomo |
| Formato | Remoto ao vivo, 42 alunos em 14 trios, seis aulas de 180 minutos |
| Ferramenta das práticas | API da Groq na camada gratuita, com dois modelos da mesma família em tamanhos diferentes; Google AI Studio como alternativa |
| Preparação | Conta na Groq, chave de API e Python 3.9 ou mais novo, conforme o [guia do ambiente](guia-ambiente.md), até 27/11, 23h59 |

## 2. Ementa

Estudo de padrões arquiteturais para aplicações que utilizam modelos de linguagem, incluindo chamadas diretas a APIs, composição com serviços, uso de contexto, integração com sistemas, tratamento de custo, latência, privacidade, rastreabilidade e fallback. Desenvolvimento de critérios para decidir quando utilizar LLMs, RAG, agentes, workflows ou abordagens tradicionais.

## 3. O que vamos aprender

Ao final, cada estudante deverá conseguir:

1. Descrever a arquitetura de uma aplicação com LLM em componentes e dizer o que o modelo impõe ao resto do sistema: resposta que varia, latência, custo, falha parcial e saída que precisa de validação.
2. Decidir, para um problema dado, entre abordagem tradicional, chamada direta, RAG, workflow ou agente, com a justificativa no problema.
3. Selecionar modelo e provedor por medição na própria tarefa, com qualidade, custo, latência, privacidade e dependência de fornecedor.
4. Estimar custo e latência de uma arquitetura para um volume dado e aplicar padrões que os reduzem, declarando o efeito na qualidade.
5. Projetar o tratamento de falha do modelo, com detecção, caminho de reserva e degradação definidos.
6. Registrar e defender decisões de arquitetura, inclusive de privacidade e rastreabilidade, num documento que outro engenheiro consegue revisar.

## 4. Conteúdo programático

A aplicação com LLM como sistema; critérios de decisão entre abordagem tradicional, chamada direta, RAG, workflow e agente; seleção de modelo e provedor; custo e latência como requisitos; falha, fallback, degradação e dependência de fornecedor; privacidade, rastreabilidade e registro de decisão arquitetural.

## 5. Calendário e produtos

Horário de Brasília. Almoço dos sábados: 12h às 14h, fora da carga. Não há aula em 04 e 05/12.

| Aula | Data e horário | Tema | O que o trio produz |
|---|---|---|---|
| 1 | 27/11/2026 (sexta), 19h às 22h | O modelo como componente de um sistema | Diagrama de componentes v1 do caso |
| 2 | 28/11/2026 (sábado), 09h às 12h | Quanto de LLM o problema pede | Degrau mínimo de cinco problemas e do caso |
| 3 | 28/11/2026 (sábado), 14h às 17h | Seleção de modelo e provedor | Critério de aceite, medição em dois modelos e matriz |
| 4 | 11/12/2026 (sexta), 19h às 22h | Custo e latência como requisito | Orçamento mensal e duas otimizações |
| 5 | 12/12/2026 (sábado), 09h às 12h | Falha, fallback e dependência de fornecedor | Tabela de modos de falha e caminho de reserva |
| 6 | 12/12/2026 (sábado), 14h às 17h | Privacidade, rastreabilidade e decisão registrada | Documento fechado, revisão entre trios e ADR |

## 6. Como serão as aulas

Cada trio recebe um caso fictício na aula 1 e o carrega pelas seis aulas. São cinco casos; cada caso fica com dois ou três trios. O professor demonstra cada ideia num caso análogo, a Fila Clara. Depois o trio aplica a ideia no próprio caso e escreve uma seção do documento de arquitetura. Na discussão, trios com o mesmo caso comparam decisões diferentes.

| Momento | Aulas 1 e 4 | Aulas 2, 3, 5 e 6 |
|---|---:|---:|
| Abertura e retomada | 15min | 10min |
| Conceitos, mecanismos e exemplos resolvidos | 50min | 45min |
| Demonstração do professor | 10min | 10min |
| Prática acompanhada | 25min | 25min |
| Organização e entrada nas salas | 8min | 8min |
| Prática em trio | 42min | 52min |
| Retorno das salas | 8min | 8min |
| Discussão de três casos | 12min | 12min |
| Registro e fechamento | 10min | 10min |
| **Total** | **180min** | **180min** |

A aula 4 tem retomada de 15 minutos porque vem depois de duas semanas sem aula. Os slides explicam cada conceito em três telas: definição e funcionamento, exemplo resolvido, limite e pergunta com resposta comentada. Dúvidas vão pelo chat e são respondidas no meio e no fim de cada hora.

## 7. Ferramenta e dados

As práticas usam a API da Groq na camada gratuita, sem cartão de crédito. Os modelos de referência são `openai/gpt-oss-20b` e `openai/gpt-oss-120b`, da mesma família e em tamanhos diferentes. O custo é estimado pela tabela pública de preço: a fatura na camada gratuita é zero, e a disciplina estima quanto a arquitetura custaria em produção.

Nenhuma prática pede código ou dado do empregador. Os casos e as entradas de teste são fictícios. Quem não conseguir usar a API segue pelos planos B de cada enunciado: Google AI Studio, respostas gravadas pelo professor ou análise de resultados registrados.

## 8. Avaliação

Duas atividades: **Atividade 1, matriz de seleção de modelo, individual (40%)**, e **Atividade 2, documento de arquitetura do trio com ADR individual (60%)**. As práticas em aula são formativas, sem nota. A [avaliação](avaliacao.md) detalha critérios, cálculo e prazos.

## 9. Estudo autônomo

| Atividade | Tempo | Entrega | Prazo |
|---|---:|---|---|
| Leitura dirigida de duas referências básicas | 2h | Fichamento curto, formativo | 03/12/2026, 23h59 |
| Atividade 1: matriz de seleção de modelo | 2h | Matriz, medições e recomendação | 09/12/2026, 23h59 |
| Atividade 2: documento de arquitetura e ADR | 2h | Documento do trio e ADR individual | 17/12/2026, 23h59 |

Horário de Brasília. Entregas na tarefa correspondente do Moodle.

## 10. Frequência, gravação e ausência

- Limite de falta: 25% da carga horária da disciplina. Acima disso há reprovação por falta, independente da nota.
- Gravação liberada 48h depois da aula, só para revisão, por 90 dias. Assistir à gravação não gera presença.
- Abono de falta somente pela Secretaria, com comprovante.
- Nenhuma atividade avaliada acontece em aula. Quem faltar a uma aula acompanha pelo documento do trio e pela gravação, e contribui com o trio antes da aula seguinte.

## 11. Acessibilidade e apoio

Slides, enunciados e glossário são enviados antes de cada aula, para o intérprete de Libras preparar o vocabulário técnico. Os diagramas têm descrição em texto e são descritos em voz alta. Contribuição por texto no trio tem o mesmo valor que a oral.

## 12. Bibliografia

Básica: Lu et al. (2023), taxonomia de sistemas com modelos de fundação; Chen, Zaharia e Zou (2023), FrugalGPT; Sculley et al. (2015), dívida técnica escondida em sistemas de ML. Complementar e uso por aula nas [referências](referencias.md).
