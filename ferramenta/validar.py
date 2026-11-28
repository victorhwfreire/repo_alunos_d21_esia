"""Validação da saída do modelo contra campos.json e comparação com a resposta esperada."""
import json
import re


class ErroFormato(ValueError):
    pass


def extrair_json(texto):
    """Lê o primeiro objeto JSON do texto. Aceita cerca de bloco ```json, recusa o resto."""
    limpo = texto.strip()
    if limpo.startswith('```'):
        limpo = re.sub(r'^```[a-zA-Z]*\s*', '', limpo)
        limpo = re.sub(r'\s*```$', '', limpo)
    ini, fim = limpo.find('{'), limpo.rfind('}')
    if ini < 0 or fim < ini:
        raise ErroFormato('a resposta não tem objeto JSON')
    try:
        obj = json.loads(limpo[ini:fim + 1])
    except ValueError as e:
        raise ErroFormato(f'JSON inválido: {e}')
    if not isinstance(obj, dict):
        raise ErroFormato('o JSON não é um objeto')
    return obj


def problemas(obj, campos):
    """Lista o que viola o contrato de campos.json. Lista vazia quer dizer saída válida."""
    erros = []
    for nome, spec in campos.items():
        if nome not in obj:
            erros.append(f'{nome}: ausente')
            continue
        v = obj[nome]
        if 'valores' in spec:
            if not any(v == ok and type(v) is type(ok) for ok in spec['valores']):
                erros.append(f'{nome}: valor fora da lista ({v!r})')
        elif v is None:
            if not spec.get('nulo'):
                erros.append(f'{nome}: null não é aceito')
        elif spec.get('tipo') == 'numero':
            if isinstance(v, bool) or not isinstance(v, (int, float)):
                erros.append(f'{nome}: não é número ({v!r})')
        elif spec.get('tipo') == 'data':
            if not isinstance(v, str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', v):
                erros.append(f'{nome}: data fora do formato AAAA-MM-DD ({v!r})')
        elif spec.get('tipo') == 'texto':
            if not isinstance(v, str) or (spec.get('padrao') and not re.fullmatch(spec['padrao'], v)):
                erros.append(f'{nome}: texto fora do padrão ({v!r})')
    extras = set(obj) - set(campos)
    if extras:
        erros.append('campos não previstos: ' + ', '.join(sorted(extras)))
    return erros


def campos_errados(obj, esperado, nomes=None):
    """Campos em que a saída difere do esperado. Número compara com tolerância de meio centavo."""
    errados = []
    for nome in nomes or list(esperado):
        v, e = obj.get(nome), esperado.get(nome)
        if isinstance(e, float) or (isinstance(e, int) and not isinstance(e, bool) and isinstance(v, float)):
            ok = isinstance(v, (int, float)) and not isinstance(v, bool) and abs(v - e) < 0.005
        else:
            ok = v == e and type(v) is type(e)
        if not ok:
            errados.append(nome)
    return errados
