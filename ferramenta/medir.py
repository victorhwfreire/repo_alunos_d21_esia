"""Roda as entradas de um caso num modelo e mede acerto, formato, latência, tokens e custo estimado.

Exemplos:
  python medir.py --caso ../casos/caso-1-ouvidoria --provedor groq --modelo openai/gpt-oss-20b
  python medir.py --caso ../casos/caso-1-ouvidoria --provedor simulado
  python medir.py --caso ../casos/caso-1-ouvidoria --gravado resultados/arquivo.jsonl
"""
import argparse
import csv
import hashlib
import json
import re
import statistics
import sys
import time
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from llm import FalhaModelo, Resposta, chamar  # noqa: E402
from validar import ErroFormato, campos_errados, extrair_json, problemas  # noqa: E402


def carregar_caso(pasta, arquivo_prompt=None):
    pasta = Path(pasta)
    prompt = Path(arquivo_prompt) if arquivo_prompt else pasta / 'prompt.md'
    entradas = [json.loads(l) for l in (pasta / 'entradas.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
    campos = json.loads((pasta / 'campos.json').read_text(encoding='utf-8'))
    return prompt.read_text(encoding='utf-8'), campos, entradas


def mensagens(prompt, entrada):
    usuario = entrada['texto']
    if entrada.get('recebido_em'):
        usuario = f"recebido_em: {entrada['recebido_em']}\n\n{usuario}"
    return [{'role': 'system', 'content': prompt}, {'role': 'user', 'content': usuario}]


def preco(provedor, modelo):
    tabela = json.loads((AQUI / 'precos.json').read_text(encoding='utf-8'))
    for p in tabela['modelos']:
        if p['provedor'] == provedor and p['modelo'] == modelo:
            return p, tabela['consultado_em']
    return None, tabela['consultado_em']


def custo(p, tin, tout):
    if not p or tin is None or tout is None:
        return None
    return (tin * p['entrada'] + tout * p['saida']) / 1_000_000


def carregar_regra(pasta):
    """Importa regra.py da pasta do caso: função classificar(entrada) que devolve dict ou None."""
    import importlib.util
    arquivo = Path(pasta) / 'regra.py'
    if not arquivo.exists():
        sys.exit(f'O caso não tem regra.py: {arquivo}')
    spec = importlib.util.spec_from_file_location('regra_do_caso', arquivo)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.classificar


def chamar_regra(classificar, ent):
    inicio = time.perf_counter()
    obj = classificar(ent)
    texto = '' if obj is None else json.dumps(obj, ensure_ascii=False)
    return Resposta(texto, 0, 0, time.perf_counter() - inicio, 'regra', 'regra', origem='regra sem modelo (degrau 0)')


def chamar_com_espera(args, msgs, esperado):
    """Respeita o limite de requisições: em 429 espera e tenta de novo, até 3 vezes."""
    for tentativa in range(4):
        try:
            return chamar(args.provedor, args.modelo, msgs, temperatura=args.temperatura, timeout=args.timeout,
                          esforco=args.esforco, json_mode=args.json, resposta_simulada=esperado), None
        except FalhaModelo as e:
            if e.tipo == 'limite' and tentativa < 3:
                espera = e.espera or 10 * (tentativa + 1)
                print(f'  limite de requisições: espero {espera:.0f} s e tento de novo')
                time.sleep(espera)
                continue
            return None, e
    return None, FalhaModelo('limite', 'limite persistente')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--caso', required=True, help='pasta do caso, com prompt.md, campos.json e entradas.jsonl')
    ap.add_argument('--provedor', default='groq', choices=['groq', 'gemini', 'simulado', 'regra'],
                    help='regra: usa a função classificar de regra.py na pasta do caso, sem modelo')
    ap.add_argument('--modelo', default='openai/gpt-oss-20b')
    ap.add_argument('--prompt', help='arquivo de prompt no lugar do prompt.md do caso')
    ap.add_argument('--campos', help='campos que contam para o acerto, separados por vírgula (padrão: todos)')
    ap.add_argument('--repeticoes', type=int, default=1, help='quantas vezes rodar cada entrada')
    ap.add_argument('--limite', type=int, help='rodar só as N primeiras entradas')
    ap.add_argument('--pausa', type=float, default=3.0, help='segundos entre chamadas (o plano gratuito da Groq aceita 30 por minuto)')
    ap.add_argument('--temperatura', type=float, default=0)
    ap.add_argument('--timeout', type=float, default=60)
    ap.add_argument('--esforco', choices=['low', 'medium', 'high'], help='esforço de raciocínio, para modelos que aceitam')
    ap.add_argument('--json', action='store_true', help='pede ao provedor a saída em modo JSON')
    ap.add_argument('--gravado', help='reproduz as respostas de uma execução anterior (arquivo .jsonl) sem chamar o provedor')
    ap.add_argument('--saida', default='resultados', help='pasta dos resultados')
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')

    if args.provedor in ('simulado', 'regra'):
        args.modelo = args.provedor
    classificar = carregar_regra(args.caso) if args.provedor == 'regra' else None
    prompt, campos, entradas = carregar_caso(args.caso, args.prompt)
    if args.limite:
        entradas = entradas[:args.limite]
    nomes = args.campos.split(',') if args.campos else None
    gravadas = {}
    if args.gravado:
        for linha in Path(args.gravado).read_text(encoding='utf-8').splitlines():
            if linha.strip():
                g = json.loads(linha)
                gravadas.setdefault(g['id'], []).append(g)
        primeira = next(iter(gravadas.values()))[0]
        args.provedor, args.modelo = primeira['provedor'], primeira['modelo']
    versao_prompt = hashlib.sha256(prompt.encode('utf-8')).hexdigest()[:8]
    p, consulta = preco(args.provedor, args.modelo)
    if args.provedor == 'regra':
        p = {'entrada': 0, 'saida': 0, 'fonte': 'regra sem modelo, que não chama API'}
    caso = Path(args.caso).name
    quando = datetime.now()
    if args.gravado:
        origem = f'reprodução de {Path(args.gravado).name}' + (' (gravação de simulação)' if args.provedor == 'simulado' else '')
    else:
        origem = {'simulado': 'simulação', 'regra': 'regra sem modelo (degrau 0)'}.get(args.provedor, 'execução real')
    print(f'Caso {caso} · {args.provedor} · {args.modelo} · prompt {versao_prompt} · {origem}')

    linhas, brutos = [], []
    for rep in range(args.repeticoes):
        for i, ent in enumerate(entradas):
            msgs = mensagens(prompt, ent)
            if args.gravado:
                g = (gravadas.get(ent['id']) or [None])[min(rep, len(gravadas.get(ent['id']) or [None]) - 1)]
                if g is None:
                    resp, erro = None, FalhaModelo('http', 'entrada sem gravação')
                elif g.get('falha'):
                    resp, erro = None, FalhaModelo(g['falha'], 'falha gravada')
                else:
                    resp, erro = Resposta(g['texto'], g['tokens_entrada'], g['tokens_saida'], g['latencia_s'], g['modelo'], g['provedor'], origem), None
            elif classificar:
                resp, erro = chamar_regra(classificar, ent), None
            else:
                if i or rep:
                    time.sleep(args.pausa if args.provedor != 'simulado' else 0)
                resp, erro = chamar_com_espera(args, msgs, ent['esperado'])
            linha = dict(id=ent['id'], repeticao=rep + 1, dificuldade=ent.get('dificuldade', ''), falha_chamada='', formato_ok=False,
                         acerto=False, campos_errados='', problemas='', latencia_s='', tokens_entrada='', tokens_saida='', custo_usd='', resposta='')
            if erro:
                linha['falha_chamada'] = erro.tipo
                linha['problemas'] = str(erro)
                brutos.append(dict(id=ent['id'], provedor=args.provedor, modelo=args.modelo, falha=erro.tipo, detalhe=str(erro)))
            else:
                c = custo(p, resp.tokens_entrada, resp.tokens_saida)
                linha.update(latencia_s=round(resp.latencia_s, 3), tokens_entrada=resp.tokens_entrada, tokens_saida=resp.tokens_saida,
                             custo_usd='' if c is None else f'{c:.8f}', resposta=resp.texto.replace('\n', ' ')[:300])
                brutos.append(dict(id=ent['id'], provedor=resp.provedor, modelo=resp.modelo, texto=resp.texto, tokens_entrada=resp.tokens_entrada,
                                   tokens_saida=resp.tokens_saida, latencia_s=resp.latencia_s, quando=datetime.now().isoformat(timespec='seconds')))
                try:
                    obj = extrair_json(resp.texto)
                    probs = problemas(obj, campos)
                    linha['formato_ok'] = not probs
                    linha['problemas'] = '; '.join(probs)
                    errados = campos_errados(obj, ent['esperado'], nomes)
                    linha['campos_errados'] = ','.join(errados)
                    linha['acerto'] = not errados
                except ErroFormato as e:
                    linha['problemas'] = str(e)
                    linha['campos_errados'] = 'todos'
            marca = 'ok ' if linha['acerto'] else 'ERRO'
            print(f"  {marca} {ent['id']} {linha['falha_chamada'] or linha['campos_errados'] or ''}")
            linhas.append(linha)

    destino = Path(args.saida)
    destino.mkdir(parents=True, exist_ok=True)
    base = destino / f"{caso}__{re.sub(r'[^A-Za-z0-9.-]+', '-', args.modelo)}__{quando:%Y%m%d-%H%M%S}"
    with open(base.with_suffix('.csv'), 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader()
        w.writerows(linhas)
    if not args.gravado:
        base.with_suffix('.jsonl').write_text(''.join(json.dumps(b, ensure_ascii=False) + '\n' for b in brutos), encoding='utf-8')
    resumo = resumir(linhas, args, caso, versao_prompt, origem, quando, p, consulta, nomes)
    base.with_suffix('.md').write_text(resumo, encoding='utf-8')
    print('\n' + resumo)
    print(f'Arquivos: {base}.csv, .md' + ('' if args.gravado else ' e .jsonl (respostas brutas, para reproduzir)'))


def resumir(linhas, args, caso, versao_prompt, origem, quando, p, consulta, nomes):
    n = len(linhas)
    respondeu = [l for l in linhas if not l['falha_chamada']]
    pct = lambda k, t: f'{k}/{t} ({100 * k / t:.0f}%)' if t else 'N/D'
    dificeis = [l for l in linhas if l['dificuldade'] == 'dificil']
    lat = [l['latencia_s'] for l in respondeu if l['latencia_s'] != '']
    tin = [l['tokens_entrada'] for l in respondeu if isinstance(l['tokens_entrada'], int)]
    tout = [l['tokens_saida'] for l in respondeu if isinstance(l['tokens_saida'], int)]
    custos = [float(l['custo_usd']) for l in respondeu if l['custo_usd'] != '']
    media = lambda xs: f'{statistics.mean(xs):.0f}' if xs else 'N/D'
    linhas_md = [
        f'# Medição: {caso} em {args.modelo}', '',
        f'- Data: {quando:%Y-%m-%d %H:%M} · provedor {args.provedor} · origem: {origem}',
        f'- Prompt: versão {versao_prompt} · temperatura {args.temperatura}' + (f' · esforço {args.esforco}' if args.esforco else '') + (' · modo JSON' if args.json else ''),
        f'- Campos do acerto: {", ".join(nomes) if nomes else "todos"} · repetições: {args.repeticoes}', '',
        '| Medida | Valor |', '|---|---|',
        f'| Chamadas | {n} |',
        f'| Falhas de chamada | {sum(1 for l in linhas if l["falha_chamada"])} |',
        f'| Formato válido | {pct(sum(1 for l in respondeu if l["formato_ok"]), n)} |',
        f'| Acerto (todos os campos do critério) | {pct(sum(1 for l in linhas if l["acerto"]), n)} |',
        f'| Acerto nas entradas difíceis | {pct(sum(1 for l in dificeis if l["acerto"]), len(dificeis))} |',
        f'| Latência mediana / máxima (s) | {statistics.median(lat):.2f} / {max(lat):.2f} |' if lat else '| Latência (s) | N/D |',
        f'| Tokens médios de entrada / saída | {media(tin)} / {media(tout)} |',
        f'| Custo médio por chamada (USD) | {statistics.mean(custos):.6f} |' if custos else '| Custo por chamada | N/D (modelo fora de precos.json) |',
        f'| Custo estimado de 1.000 chamadas (USD) | {1000 * statistics.mean(custos):.4f} |' if custos else '| Custo de 1.000 chamadas | N/D |',
        '',
    ]
    if p:
        linhas_md.append(f'Preço usado: {p["entrada"]} (entrada) e {p["saida"]} (saída) USD por 1 milhão de tokens, consultado em {consulta} em {p["fonte"]}. Na camada gratuita a fatura é zero; o custo é estimativa de produção.')
    if args.provedor == 'simulado':
        linhas_md.append('SIMULAÇÃO: o provedor simulado devolve a resposta esperada. Serve para testar o caminho, não mede modelo nenhum.')
    if n < 30:
        linhas_md.append(f'Amostra de {n} chamadas: diferença de uma ou duas entradas entre modelos pode ser acaso. Repita antes de decidir.')
    return '\n'.join(linhas_md) + '\n'


if __name__ == '__main__':
    main()
