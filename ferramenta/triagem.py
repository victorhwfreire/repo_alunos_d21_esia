"""Esqueleto de aplicação da Fila Clara: triagem de um chamado com o modelo como componente.

Usado nas demonstrações das aulas 1, 5 e 6. Compare os dois modos:
  python triagem.py "Vazamento de gás perto da bancada 4 do Laboratório!" --tratamento sem --falha saida-invalida
  python triagem.py "Vazamento de gás perto da bancada 4 do Laboratório!" --tratamento com --falha saida-invalida

Falhas injetáveis: nenhuma, indisponivel, limite, lenta, saida-invalida, errada.
"""
import argparse
import hashlib
import json
import sys
import time
import uuid
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from llm import FALHAS, FalhaModelo, chamar  # noqa: E402
from validar import ErroFormato, extrair_json, problemas  # noqa: E402

CASO = AQUI.parent / 'casos' / 'fila-clara'
DISJUNTOR = AQUI / 'resultados' / 'disjuntor.json'
LIMIAR_DISJUNTOR = 3
PAUSA_DISJUNTOR_S = 60
RISCO = ('gás', 'gas', 'fio', 'faísca', 'faisca', 'vazamento', 'machucar', 'fogo', 'choque', 'parou')


def prioridade(impacto, urgencia):
    """Regra R1: lógica determinística, fora do modelo."""
    soma = impacto + urgencia
    return 'alta' if soma >= 5 else 'media' if soma >= 3 else 'baixa'


def resposta_simulada(texto):
    for linha in (CASO / 'entradas.jsonl').read_text(encoding='utf-8').splitlines():
        e = json.loads(linha)
        if e['texto'].strip().lower() == texto.strip().lower():
            return e['esperado']
    return {'departamento': 'outro', 'impacto': 1, 'urgencia': 1}


def regra_de_palavras(texto):
    """Caminho determinístico de reserva: pior que o modelo, mas sempre responde."""
    t = texto.lower()
    depto = 'oficina' if 'oficina' in t else 'laboratorio' if 'laborat' in t else None
    risco = any(p in t for p in RISCO)
    return depto, (3, 3) if risco else (2, 2)


def sem_tratamento(texto, args, prompt):
    """Chamada direta: sem timeout curto, sem validação, sem reserva. Qualquer falha chega ao usuário."""
    resp = chamar(args.provedor, args.modelo, msgs(prompt, texto), timeout=120, falha=args.falha,
                  resposta_simulada=resposta_simulada(texto))
    obj = json.loads(resp.texto)
    return dict(caminho='modelo', **obj, prioridade=prioridade(obj['impacto'], obj['urgencia'])), resp, []


def com_tratamento(texto, args, prompt, campos):
    falhas = []
    if disjuntor_aberto():
        falhas.append('disjuntor aberto: modelo não foi chamado')
    else:
        for modelo, tentativas in [(args.modelo, 2), (args.reserva, 1)]:
            for t in range(tentativas):
                try:
                    resp = chamar(args.provedor, modelo, msgs(prompt, texto), timeout=args.timeout, falha=args.falha,
                                  resposta_simulada=resposta_simulada(texto))
                    obj = extrair_json(resp.texto)
                    probs = problemas(obj, campos)
                    if probs:
                        raise ErroFormato('; '.join(probs))
                    registrar_sucesso()
                    resultado = dict(caminho='modelo' if modelo == args.modelo else 'modelo de reserva', **obj,
                                     prioridade=prioridade(obj['impacto'], obj['urgencia']))
                    depto, (imp, _) = regra_de_palavras(texto)
                    if imp == 3 and obj['impacto'] < 3:
                        resultado['caminho'] += ' + revisão humana'
                        falhas.append('divergência: o texto cita risco e o modelo deu impacto menor que 3')
                    return resultado, resp, falhas
                except (FalhaModelo, ErroFormato) as e:
                    tipo = e.tipo if isinstance(e, FalhaModelo) else 'saida_invalida'
                    falhas.append(f'{modelo}, tentativa {t + 1}: {tipo}')
                    registrar_falha()
                    if tipo == 'sem_chave':
                        break
                    if t + 1 < tentativas:
                        espera = 2 ** t
                        print(f'  [{tipo}] espero {espera} s e tento de novo')
                        time.sleep(espera)
    depto, (imp, urg) = regra_de_palavras(texto)
    if depto:
        return dict(caminho='regra de palavras (reserva determinística)', departamento=depto, impacto=imp, urgencia=urg,
                    prioridade=prioridade(imp, urg)), None, falhas
    return dict(caminho='fila de triagem humana', departamento=None, impacto=None, urgencia=None,
                prioridade='media (provisória)'), None, falhas


def msgs(prompt, texto):
    return [{'role': 'system', 'content': prompt}, {'role': 'user', 'content': texto}]


def disjuntor_aberto():
    try:
        estado = json.loads(DISJUNTOR.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return False
    return estado.get('falhas', 0) >= LIMIAR_DISJUNTOR and time.time() - estado.get('desde', 0) < PAUSA_DISJUNTOR_S


def registrar_falha():
    try:
        estado = json.loads(DISJUNTOR.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        estado = {'falhas': 0}
    estado['falhas'] = estado.get('falhas', 0) + 1
    if estado['falhas'] == LIMIAR_DISJUNTOR:
        estado['desde'] = time.time()
        print(f'  disjuntor aberto por {PAUSA_DISJUNTOR_S} s depois de {LIMIAR_DISJUNTOR} falhas seguidas')
    DISJUNTOR.parent.mkdir(parents=True, exist_ok=True)
    DISJUNTOR.write_text(json.dumps(estado), encoding='utf-8')


def registrar_sucesso():
    if DISJUNTOR.exists():
        DISJUNTOR.unlink()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('texto', help='texto do chamado')
    ap.add_argument('--tratamento', choices=['sem', 'com'], default='com')
    ap.add_argument('--falha', choices=FALHAS, default='nenhuma')
    ap.add_argument('--provedor', default='simulado', choices=['groq', 'gemini', 'simulado'])
    ap.add_argument('--modelo', default='openai/gpt-oss-120b')
    ap.add_argument('--reserva', default='openai/gpt-oss-20b', help='modelo de reserva')
    ap.add_argument('--timeout', type=float, default=5)
    ap.add_argument('--registro', default=str(AQUI / 'resultados' / 'registro.jsonl'))
    ap.add_argument('--registrar-texto', action='store_true', help='guarda o texto do chamado no registro (padrão: só o hash)')
    ap.add_argument('--zerar-disjuntor', action='store_true', help='fecha o disjuntor antes de começar')
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    if args.zerar_disjuntor:
        registrar_sucesso()
    prompt = (CASO / 'prompt.md').read_text(encoding='utf-8')
    campos = json.loads((CASO / 'campos.json').read_text(encoding='utf-8'))
    inicio = time.perf_counter()
    print(f'Triagem · tratamento {args.tratamento} · falha injetada: {args.falha} · provedor {args.provedor}')
    if args.tratamento == 'sem':
        resultado, resp, falhas = sem_tratamento(texto=args.texto, args=args, prompt=prompt)
    else:
        resultado, resp, falhas = com_tratamento(args.texto, args, prompt, campos)
    total = time.perf_counter() - inicio
    for f in falhas:
        print('  ' + f)
    print(json.dumps(resultado, ensure_ascii=False))
    print(f'Tempo de ponta a ponta: {total:.2f} s')
    registro = dict(
        id=uuid.uuid4().hex[:12], quando=datetime.now().isoformat(timespec='seconds'), tratamento=args.tratamento,
        caminho=resultado['caminho'], provedor=args.provedor, modelo=resp.modelo if resp else None,
        versao_prompt=hashlib.sha256(prompt.encode('utf-8')).hexdigest()[:8],
        parametros=dict(temperatura=0, timeout_s=args.timeout if args.tratamento == 'com' else 120),
        entrada_sha256=hashlib.sha256(args.texto.encode('utf-8')).hexdigest()[:16], entrada_caracteres=len(args.texto),
        tokens_entrada=resp.tokens_entrada if resp else None, tokens_saida=resp.tokens_saida if resp else None,
        latencia_modelo_s=round(resp.latencia_s, 3) if resp else None, latencia_total_s=round(total, 3),
        origem=resp.origem if resp else 'sem chamada ao modelo', falhas=falhas,
        resultado={k: resultado[k] for k in ('departamento', 'impacto', 'urgencia', 'prioridade')})
    if args.registrar_texto:
        registro['entrada_texto'] = args.texto
    Path(args.registro).parent.mkdir(parents=True, exist_ok=True)
    with open(args.registro, 'a', encoding='utf-8') as f:
        f.write(json.dumps(registro, ensure_ascii=False) + '\n')
    print(f'Registro gravado em {args.registro} (id {registro["id"]})')


if __name__ == '__main__':
    main()
