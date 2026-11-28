# Guia do ambiente

Faça este guia até sexta, 27/11, 23h59. A aula 3, no sábado às 14h, usa a API na prática do trio. Quem não conseguir rodar com a chave participa igual: confere a medição de um colega do trio ou reproduz a gravação do professor com `--gravado`. A medição simulada só testa o caminho, porque não mede modelo.

## O que você precisa

- conta gratuita na Groq, sem cartão de crédito;
- uma chave de API da Groq;
- Python 3.9 ou mais novo. A ferramenta usa só a biblioteca padrão: não há `pip install`.

## Passos

1. Crie a conta em `https://console.groq.com` com o seu e-mail.
2. No console, abra "API Keys" e crie uma chave com o nome `d21`. Copie a chave: ela aparece uma vez.
3. Guarde a chave numa variável de ambiente, nunca num arquivo do kit.

No PowerShell, para a sessão atual:

```text
$env:GROQ_API_KEY = "cole-a-chave-aqui"
```

No macOS ou Linux:

```text
export GROQ_API_KEY="cole-a-chave-aqui"
```

4. Confira o Python com `python --version`. No macOS ou Linux o comando pode ser `python3`.
5. Na pasta `ferramenta/` do kit, rode a medição simulada. Ela não chama a API:

```text
python medir.py --caso ../casos/fila-clara --provedor simulado --limite 3
```

6. Rode a medição real com 3 entradas:

```text
python medir.py --caso ../casos/fila-clara --modelo openai/gpt-oss-20b --limite 3
```

Pronto: o comando termina com uma tabela de resumo e grava três arquivos em `ferramenta/resultados/`.

## Limites da camada gratuita

A Groq aplica o limite por conta. Em 26/11/2026, a página de limites mostrava 30 requisições por minuto e 1.000 por dia para os dois modelos da disciplina. A ferramenta espera 3 segundos entre chamadas e repete a chamada quando recebe o erro 429. Uma medição de 15 entradas leva cerca de 1 minuto.

## Se algo falhar

| Sintoma | O que fazer |
|---|---|
| `sem_chave` | defina `GROQ_API_KEY` na mesma janela do terminal em que roda o comando |
| erro 401 | a chave está errada ou foi apagada; crie outra |
| erro 429 repetido | espere 1 minuto ou rode com `--pausa 6` |
| `python` não encontrado | instale o Python 3 pelo site oficial e abra um terminal novo |
| sem conta na Groq | use o Google AI Studio: crie a chave em `https://aistudio.google.com`, defina `GEMINI_API_KEY` e rode com `--provedor gemini --modelo` e o nome que o console mostra |
| nenhuma API funciona | use as respostas gravadas pelo professor, com `--gravado`, conforme o plano B de cada prática |

Não coloque a chave em arquivo do kit, em captura de tela nem no chat da aula.
