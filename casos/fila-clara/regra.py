"""Regra sem modelo para a triagem da Fila Clara: o degrau 0 da escada.

Devolve None quando não acha o departamento. Não sabe quando erra: um texto sem
palavra de risco recebe impacto 1 e urgência 1, mesmo que o caso seja sério.
"""
# Busca por trecho: 'gas ' leva espaço para não casar com "gasto", e por isso perde "gas." e "gas" no fim
# do texto; 'fio' casa dentro de "desafio", e 'parou' dentro de "disparou" e "preparou".
RISCO = ('gás', 'gas ', 'vazamento', 'fio', 'faísca', 'fogo', 'choque', 'machucar', 'parou')


def classificar(entrada):
    texto = entrada['texto'].lower()
    departamento = 'oficina' if 'oficina' in texto else 'laboratorio' if 'laborat' in texto else None
    if departamento is None:
        return None
    if any(p in texto for p in RISCO):
        return {'departamento': departamento, 'impacto': 3, 'urgencia': 3}
    return {'departamento': departamento, 'impacto': 1, 'urgencia': 1}
