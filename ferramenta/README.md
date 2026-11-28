# Ferramenta da D2.1

Python 3.9 ou mais novo, só biblioteca padrão. Rode os comandos dentro desta pasta. A configuração da chave está no [guia do ambiente](../guia-ambiente.md).

| Arquivo | Para que serve | Aula |
|---|---|---|
| `medir.py` | roda as entradas de um caso num modelo e mede acerto, formato, latência, tokens e custo estimado | 3 e 4 |
| `triagem.py` | esqueleto de aplicação da Fila Clara, com falhas injetáveis e registro de cada chamada | 1, 5 e 6 |
| `llm.py` | cliente das APIs compatíveis com a da OpenAI (Groq e Google AI Studio) | todas |
| `validar.py` | confere a saída contra `campos.json` e compara com a resposta esperada | todas |
| `precos.json` | preço público por 1 milhão de tokens, com data e fonte | 3 e 4 |

## Medir um modelo

```text
python medir.py --caso ../casos/caso-1-ouvidoria --modelo openai/gpt-oss-20b
python medir.py --caso ../casos/caso-1-ouvidoria --modelo openai/gpt-oss-120b
```

Cada medição grava três arquivos em `resultados/`: `.md` (resumo), `.csv` (uma linha por entrada) e `.jsonl` (respostas brutas). Opções úteis:

- `--prompt meu-prompt.md`: usa outro prompt no lugar do `prompt.md` do caso;
- `--campos tipo,urgente`: conta acerto só nesses campos;
- `--repeticoes 2`: roda cada entrada duas vezes, para ver a variação;
- `--limite 5`: roda só as 5 primeiras entradas;
- `--gravado resultados/arquivo.jsonl`: reproduz uma execução anterior sem chamar a API;
- `--provedor simulado`: testa o caminho sem rede. A resposta simulada é a esperada: não mede modelo.

## Rodar o esqueleto de aplicação

```text
python triagem.py "Vazamento de gás perto da bancada 4 do Laboratório!" --tratamento sem --falha saida-invalida
python triagem.py "Vazamento de gás perto da bancada 4 do Laboratório!" --tratamento com --falha saida-invalida --zerar-disjuntor
```

Falhas injetáveis: `indisponivel`, `limite`, `lenta`, `saida-invalida` e `errada`. O padrão é o provedor simulado; acrescente `--provedor groq` para chamar a API. Cada execução acrescenta uma linha em `resultados/registro.jsonl`.

Não guarde a chave de API em nenhum arquivo desta pasta.
