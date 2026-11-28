"""Cliente mínimo para APIs compatíveis com a da OpenAI (Groq e Google AI Studio).

Só biblioteca padrão do Python 3.9 ou mais novo. Também tem dois modos sem rede:
`simulado` (resposta fixa, para testar o caminho) e injeção de falha (para a aula 5).
"""
import json
import os
import socket
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field

PROVEDORES = {
    'groq': dict(url='https://api.groq.com/openai/v1/chat/completions', chave='GROQ_API_KEY'),
    'gemini': dict(url='https://generativelanguage.googleapis.com/v1beta/openai/chat/completions', chave='GEMINI_API_KEY'),
}

FALHAS = ['nenhuma', 'indisponivel', 'limite', 'lenta', 'saida-invalida', 'errada']


class FalhaModelo(Exception):
    """Falha na chamada. `tipo` é um de: sem_chave, indisponivel, limite, timeout, http."""

    def __init__(self, tipo, detalhe='', espera=None):
        super().__init__(f'{tipo}: {detalhe}' if detalhe else tipo)
        self.tipo = tipo
        self.detalhe = detalhe
        self.espera = espera


@dataclass
class Resposta:
    texto: str
    tokens_entrada: object
    tokens_saida: object
    latencia_s: float
    modelo: str
    provedor: str
    origem: str = 'execução real'
    bruto: dict = field(default_factory=dict)


def chamar(provedor, modelo, mensagens, temperatura=0, timeout=60, esforco=None, json_mode=False,
           falha='nenhuma', resposta_simulada=None):
    """Faz uma chamada e devolve Resposta, ou levanta FalhaModelo."""
    inicio = time.perf_counter()
    if falha == 'indisponivel':
        raise FalhaModelo('indisponivel', 'falha injetada: o provedor devolveu 503')
    if falha == 'limite':
        raise FalhaModelo('limite', 'falha injetada: 429, limite de requisições', espera=2)
    if falha == 'lenta':
        # O provedor "trava" por 20 s. Quem chamou com timeout menor recebe timeout.
        atraso = 20
        if timeout < atraso:
            time.sleep(timeout)
            raise FalhaModelo('timeout', f'falha injetada: sem resposta em {timeout} s')
        time.sleep(atraso)

    if provedor == 'simulado':
        texto = json.dumps(resposta_simulada if resposta_simulada is not None else {}, ensure_ascii=False)
        entrada = sum(len(m['content']) for m in mensagens) // 4
        resp = Resposta(texto, entrada, len(texto) // 4, time.perf_counter() - inicio, modelo, 'simulado',
                        origem='simulação (tokens estimados por caracteres/4)')
    else:
        resp = _http(provedor, modelo, mensagens, temperatura, timeout, esforco, json_mode, inicio)

    if falha == 'saida-invalida':
        resp.texto = 'Claro! Classifiquei o pedido como urgente e mandei para a área certa.'
        resp.origem += ' + falha injetada (saída fora do formato)'
    elif falha == 'errada':
        resp.texto = _trocar_um_valor(resp.texto)
        resp.origem += ' + falha injetada (resposta plausível e errada)'
    return resp


def _http(provedor, modelo, mensagens, temperatura, timeout, esforco, json_mode, inicio):
    if provedor not in PROVEDORES:
        raise FalhaModelo('http', f'provedor desconhecido: {provedor}')
    cfg = PROVEDORES[provedor]
    chave = os.environ.get(cfg['chave'])
    if not chave:
        raise FalhaModelo('sem_chave', f'defina a variável de ambiente {cfg["chave"]}')
    corpo = {'model': modelo, 'messages': mensagens, 'temperature': temperatura}
    if esforco:
        corpo['reasoning_effort'] = esforco
    if json_mode:
        corpo['response_format'] = {'type': 'json_object'}
    req = urllib.request.Request(cfg['url'], data=json.dumps(corpo).encode('utf-8'), method='POST', headers={
        'Authorization': 'Bearer ' + chave, 'Content-Type': 'application/json', 'User-Agent': 'd21-ferramenta/1.0'})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            dados = json.loads(r.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        detalhe = e.read().decode('utf-8', errors='replace')[:300]
        if e.code == 429:
            espera = e.headers.get('retry-after')
            raise FalhaModelo('limite', detalhe, espera=float(espera) if espera and espera.replace('.', '', 1).isdigit() else None)
        if e.code >= 500:
            raise FalhaModelo('indisponivel', f'{e.code} {detalhe}')
        raise FalhaModelo('http', f'{e.code} {detalhe}')
    except (TimeoutError, socket.timeout):
        raise FalhaModelo('timeout', f'sem resposta em {timeout} s')
    except urllib.error.URLError as e:
        if isinstance(e.reason, (TimeoutError, socket.timeout)):
            raise FalhaModelo('timeout', f'sem resposta em {timeout} s')
        raise FalhaModelo('indisponivel', str(e.reason))
    latencia = time.perf_counter() - inicio
    mensagem = (dados.get('choices') or [{}])[0].get('message') or {}
    uso = dados.get('usage') or {}
    return Resposta(mensagem.get('content') or '', uso.get('prompt_tokens'), uso.get('completion_tokens'),
                    latencia, dados.get('model', modelo), provedor, bruto=dados)


def _trocar_um_valor(texto):
    """Troca um valor do JSON por outro do mesmo tipo, mantendo o formato válido.

    Prefere número (impacto 3 vira 1), depois booleano, depois texto.
    """
    ini, fim = texto.find('{'), texto.rfind('}')
    try:
        obj = json.loads(texto[ini:fim + 1])
    except ValueError:
        return texto
    for tipo in (int, bool, str):
        for chave, valor in obj.items():
            if type(valor) is tipo:
                if tipo is int:
                    obj[chave] = 1 if valor != 1 else 3
                elif tipo is bool:
                    obj[chave] = not valor
                else:
                    obj[chave] = 'outro' if valor != 'outro' else 'oficina'
                return json.dumps(obj, ensure_ascii=False)
    return texto
