# Contingência

O que fazer quando uma dependência falha durante a prática. Cada enunciado tem o seu plano B; esta página junta as alternativas comuns.

| Falha | Alternativa | Como registrar a origem |
|---|---|---|
| Sem chave da Groq | Google AI Studio com `--provedor gemini` | execução real, provedor gemini |
| Limite de taxa (429) | `--pausa 6` ou `--limite 8` | execução real, amostra menor |
| Nenhuma API responde | respostas gravadas pelo professor: `python medir.py --caso ../casos/<seu-caso> --gravado ../gravacoes/<arquivo>.jsonl` | reprodução de gravação |
| Sem Python | o colega do trio roda; você confere o `.md` gerado | execução observada |
| Sem gravação do seu caso | análise do resultado da Fila Clara em `gravacoes/` | análise de resultado registrado |

A pasta `gravacoes/` recebe as respostas que o professor gravou no ensaio. Se ela estiver vazia, o ensaio ainda não aconteceu: use a alternativa da linha anterior.

Nunca preencha número que você não mediu. Escreva N/D e o motivo.
