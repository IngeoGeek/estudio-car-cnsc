# -*- coding: utf-8 -*-
"""Construye dist/: index.html autocontenido + sw.js + manifest + íconos."""
import json, base64, os, re, sys, shutil, hashlib
from collections import Counter
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, 'content'))
import base, m_agua, m_sanc, m_gest, m_datos, m_comp, m_sac, mm_agua, mm_control, mm_admin, mm_balance, mm_extra, mm_rewrite, ensayos, mm_inversion, mm_curso, mm_mipg, notas, notas_j, mm_juridico, mm_pyr

packs = m_gest.MODS[:1] + m_agua.MODS + m_gest.MODS[1:2] + m_sanc.MODS + m_gest.MODS[2:] + m_datos.MODS + m_comp.MODS + m_sac.MODS + mm_admin.MODS + mm_inversion.MODS + mm_mipg.MODS + mm_juridico.MODS + mm_pyr.MODS
mods = sorted([p['mod'] for p in packs], key=lambda m: int(m['n']))
qs = [q for p in packs for q in p['qs']]
for src in (mm_agua.QS, mm_control.QS, mm_admin.QS, mm_extra.QS, mm_inversion.QS, mm_curso.QS, mm_mipg.QS, mm_juridico.QS):
    for mid, lst in src.items():
        for q in lst:
            q['m'] = mid
            if q['id'] in mm_balance.SHORT: q['o'][0]['t'] = mm_balance.SHORT[q['id']]
            rw = mm_rewrite.R.get(q['id'])
            if rw:
                q['c'] = rw['c']; q['p'] = rw['p']
                for i, (t, fb) in rw.get('o', {}).items(): q['o'][i]['t'] = t; q['o'][i]['fb'] = fb
            qs.append(q)
from balance import B
import itertools
_k = 0
for q in qs:
    if q['id'] in B:
        nb = B[q['id']]; assert len(nb) == len(q['o']), q['id']
        orig = [o['t'] for o in q['o']]
        target = _k % 3; _k += 1
        best = None
        for combo in itertools.product(*[(nb[i], orig[i]) for i in range(len(orig))]):
            L = [len(t) for t in combo]; r = sorted(L).index(L[0])
            if r == target: best = combo; break
        best = best or nb
        for o, t in zip(q['o'], best): o['t'] = t
cards = [c for p in packs for c in p['cards']]
for _p in packs:
    _mid = _p['mod']['id']
    _p['mod']['micro'] += mm_curso.MICRO.get(_mid, [])
    for _i, _c in enumerate(mm_curso.CARDS.get(_mid, [])):
        _c = dict(_c); _c['m'] = _mid; _c['id'] = f'{_mid}k{_i+1:02d}'; cards.append(_c)
    _p['mod']['micro'] = [mm_juridico.REPL.get(_l['id'], _l) for _l in _p['mod']['micro']] + mm_juridico.MICRO.get(_mid, [])
    for _i, _c in enumerate(mm_juridico.CARDS.get(_mid, [])):
        _c = dict(_c); _c['m'] = _mid; _c['id'] = f'{_mid}j{_i+1:02d}'; cards.append(_c)
base.LIB.extend(m_sac.LIB); base.LIB.extend(mm_admin.LIB); base.LIB.extend(mm_inversion.LIB); base.LIB.extend(mm_curso.LIB); base.LIB.extend(mm_mipg.LIB); base.LIB.extend(mm_juridico.LIB)
ensayos.ENSAYOS.extend(mm_inversion.ENS); ensayos.ENSAYOS.extend(mm_curso.ENS); ensayos.ENSAYOS.extend(mm_juridico.ENS)
for l in base.LIB:
    if l['id'] == 'L1437': l['arts'] = [{'a': a, 'r': r} for a, r in m_sac.L1437_EXTRA] + l['arts']
for l in base.LIB:
    if l['id'] in mm_juridico.EXTRA_ARTS: l['arts'] = l['arts'] + [{'a': a, 'r': r} for a, r in mm_juridico.EXTRA_ARTS[l['id']]]
notas.NOTAS = [notas_j.N01 if n['id'] == 'N01' else n for n in notas.NOTAS] + notas_j.NOTAS_J
notas.GRUPOS_N.insert(1, notas_j.GRUPO_J)
LIBIDS = {l['id'] for l in base.LIB}

def lib_of(n):
    n = n or ''
    for k, v in [('Ley 1755', 'L1755'), ('Ley 1333', 'L1333'), ('Ley 2387', 'L2387'), ('Ley 1437', 'L1437'), ('Ley 99', 'L99'), ('Decreto 815', 'D815'), ('Decreto 1083', 'D815'), ('Ley 633', 'L633'), ('Decreto 1166', 'D1166'), ('Ley 1474', 'L1474'), ('Ley 2273', 'ESCAZU'), ('Decreto 2591', 'D2591'), ('Decreto 333', 'D333'), ('Ley 393', 'L393')]:
        if k in n: return v
    return ''

# ---- simulador previo (días 1-4, verificados) ----
prev = os.path.join(ROOT, 'datos')
for dn, mid in [('d01', 'M10'), ('d02', 'M10'), ('d03', 'M10'), ('d04', 'M08'), ('d05', 'M10')]:
    d = json.load(open(os.path.join(prev, dn + '.json'), encoding='utf-8'))
    for x in d['preguntas']:
        m = 'M14' if x.get('k') == 'comp' else mid
        b = x.get('b', 3)
        qs.append({'id': x['id'], 'm': m, 'c': x['c'], 'p': x['p'], 'o': [{'t': t, 'ok': i == 0, 'fb': x['x'][i]} for i, t in enumerate(x['o'])],
                   'n': x.get('n', ''), 'art': '', 'lib': lib_of(x.get('n')), 'd': 1 if b <= 2 else 3 if b >= 5 else 2, 'b': b, 'f': x.get('f', ''),
                   'r': x.get('r', ''), 'opec': ['250013', 'T'], 'k': x.get('k', 'fun'), 'v': True, 'src': 'simulador-car'})
    for i, c in enumerate(d.get('fichas', [])):
        cards.append({'id': f'{dn}c{i+1:02d}', 'm': mid, 'f': c['f'], 'r': c['r'], 'ref': 'Simulador CAR, ' + d.get('titulo', '')})

# ---- conversión al estilo examen (todas las preguntas propias) ----
import conv
faltan = [q['id'] for q in qs if q.get('est') != 'mm' and not conv.apply(q)]
print('sin convertir:', faltan)

# ---- banco ampliado v2.1: content/banco/x_Mnn.py con QS (MQ) y EX (explicación ampliada); ids nuevos ----
import glob, importlib
BANCO_EX, BANCO_IDS = {}, []
for _f in sorted(glob.glob(os.path.join(ROOT, 'content', 'banco', 'x_M*.py'))):
    _mod = importlib.import_module('banco.' + os.path.basename(_f)[:-3])
    _mid = re.match(r'x_(M\d\d)', os.path.basename(_f)).group(1)  # x_M21.py y x_M21_e.py van al mismo módulo
    for q in _mod.QS:
        q['m'] = _mid; q['src'] = 'banco-2026-12'; qs.append(q); BANCO_IDS.append(q['id'])
    BANCO_EX.update(_mod.EX)
from banco.balance_banco import SHORT as BANCO_SHORT
for q in qs:
    if q['id'] in BANCO_EX: q['ex'] = BANCO_EX[q['id']].strip()
    if q['id'] in BANCO_SHORT: q['o'][0]['t'] = BANCO_SHORT[q['id']]
    if q.get('src') == 'banco-2026-12' and q['o'][0]['fb'].startswith('Correcto. '): q['o'][0]['fb'] = q['o'][0]['fb'][10:]
assert not set(BANCO_EX) - set(BANCO_IDS), set(BANCO_EX) - set(BANCO_IDS)

# ---- banco externo 360 (sin verificar, apagado por defecto) ----
bank = json.load(open(os.path.join(ROOT, 'datos', 'banco_360.json'), encoding='utf-8'))
EJE = {1: 'M10', 2: 'M08', 3: 'M06', 4: 'M11', 5: 'M01', 6: 'M14'}
for x in bank['preguntas']:
    m = EJE[x['eje']]
    if x['eje'] == 2 and re.search(r'preventiv|flagran', (x.get('subtema', '') + x['caso']).lower()): m = 'M07'
    qs.append({'id': 'b360-' + x['id'], 'm': m, 'c': x['caso'], 'p': x['pregunta'],
               'o': [{'t': t, 'ok': i == x['correcta'], 'fb': x['explicacion'] if i == x['correcta'] else 'Distractor. Lee la explicación de la opción correcta y contrasta con la norma.'} for i, t in enumerate(x['opciones'])],
               'n': x.get('norma', ''), 'art': '', 'lib': lib_of(x.get('norma')), 'd': 2, 'b': 3, 'f': '', 'r': x.get('subtema', ''),
               'opec': ['250013', 'T'], 'k': 'comp' if x['eje'] == 6 else 'fun', 'v': False, 'src': 'banco-360'})

# ---- validación ----
err = []
ids = Counter(q['id'] for q in qs)
err += [f'id duplicado {k}' for k, v in ids.items() if v > 1]
MIDS = {m['id'] for m in mods}
for q in qs:
    if sum(o['ok'] for o in q['o']) != 1: err.append('correctas != 1 en ' + q['id'])
    if q['m'] not in MIDS: err.append('módulo inexistente ' + q['id'])
    if q.get('lib') and q['lib'] not in LIBIDS: err.append('lib inexistente ' + q['id'] + ' ' + q['lib'])
_LOW = re.compile(r'^(?:[a-záéíóúñü¿0-9−]|CAR\b|POT\b|POMCA\b|PAC\b|MIPG\b)')
for q in qs:
    if q.get('src') != 'banco-2026-12': continue
    if len(q['o']) != 4: err.append('banco: no tiene 4 opciones ' + q['id'])
    if any(not o.get('fb') for o in q['o']): err.append('banco: opción sin explicación ' + q['id'])
    if len(q.get('ex', '')) < 400: err.append('banco: explicación ampliada corta o ausente ' + q['id'])
    if any(not _LOW.match(o['t']) for o in q['o']): err.append('banco: opción no empieza en minúscula ' + q['id'])
    if not all(k in q['ex'] for k in ('**La regla.**', '**Interpretación.**', '**En este caso.**', '**Las trampas.**')): err.append('banco: ex sin las cuatro partes ' + q['id'])
for m in mods:
    for l in m['micro']:
        for f in l['fuentes']:
            if f not in LIBIDS: err.append('fuente inexistente ' + l['id'] + ' ' + f)
for o in base.ORDEN.values():
    for mid in o:
        if mid not in MIDS: err.append('orden con módulo inexistente ' + mid)
if err:
    print('\n'.join(err)); sys.exit(1)

new = [q for q in qs if q['src'] == 'claude-2026-12']
longest = sum(1 for q in new if len(q['o'][0]['t']) == max(len(o['t']) for o in q['o']))
print(f'módulos {len(mods)} · lecciones {sum(len(m["micro"]) for m in mods)} · preguntas {len(qs)} (nuevas {len(new)}, simulador {sum(q["src"]=="simulador-car" for q in qs)}, banco360 {sum(q["src"]=="banco-360" for q in qs)}) · fichas {len(cards)} · normas {len(base.LIB)}')
print(f'correcta más larga en {longest}/{len(new)} nuevas ({100*longest//max(1,len(new))} %)')
_bq = [q for q in qs if q.get('src') == 'banco-2026-12']
_bl = sum(1 for q in _bq if len(q['o'][0]['t']) == max(len(o['t']) for o in q['o']))
print(f'banco ampliado: {len(_bq)} casos · correcta más larga {_bl} ({100*_bl//max(1,len(_bq))} %) · ex promedio {sum(len(q["ex"]) for q in _bq)//max(1,len(_bq))} caracteres')
print('por módulo:', dict(Counter(q['m'] for q in qs if q['src'] != 'banco-360')))

PODS = [
 {'id': 'p01', 'f': 'p01.ogg', 't': 'Trampas de la prueba situacional CAR', 'mods': ['M14', 'M15'], 'd': 'Cómo están construidos los distractores de los casos de juicio situacional y cómo reconocerlos.'},
 {'id': 'p02', 'f': 'p02.ogg', 't': 'Cómo evitar las trampas del examen CNSC', 'mods': ['M14', 'M15'], 'd': 'Estrategia de lectura del caso y de descarte de opciones en la prueba escrita.'},
 {'id': 'p03', 'f': 'p03.ogg', 't': 'Trampas procesales de la prueba situacional CAR', 'mods': ['M10', 'M16', 'M08'], 'd': 'Términos, competencias y pasos del procedimiento que más se confunden en los casos.'},
 {'id': 'p04', 'f': 'p04.ogg', 't': 'Trampas procedimentales en el derecho ambiental', 'mods': ['M07', 'M08', 'M02', 'M03'], 'd': 'Errores de procedimiento frecuentes en permisos y en el control ambiental.'},
 {'id': 'p05', 'f': 'p05.ogg', 't': 'Cinco trampas del proceso sancionatorio ambiental', 'mods': ['M08', 'M07'], 'd': 'Las confusiones típicas del procedimiento de la Ley 1333.'},
 {'id': 'p06', 'f': 'p06.ogg', 't': 'El nuevo régimen sancionatorio ambiental colombiano', 'mods': ['M08', 'M07'], 'd': 'Qué cambió con la Ley 2387 de 2024 frente a la Ley 1333 de 2009.'},
]
import subprocess
PODDIR = os.path.join(ROOT, 'dist_pod')
for p in PODS:
    fp = os.path.join(PODDIR, p['f'])
    p['mb'] = round(os.path.getsize(fp) / 1e6, 1)
    p['dur'] = round(float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', fp]).decode().strip()))
from dif3 import SUBE as _SUBE3
_ids3 = {q['id'] for q in qs}
assert not set(_SUBE3) - _ids3, set(_SUBE3) - _ids3
for q in qs:
    if q['id'] in _SUBE3: q['d'] = 3
import genially
DATA = {'genially': genially.GEN, 'gtemas': [list(x) for x in genially.TEMAS], 'pyr': mm_pyr.PYR, 'ejes': [[e, t, c, [list(x) for x in subs]] for e, t, c, subs in mm_pyr.EJES], 'notas': notas.NOTAS, 'gnotas': [{'id': a, 't': b} for a, b in notas.GRUPOS_N], 'ensayos': ensayos.ENSAYOS, 'grupos': ensayos.GRUPOS, 'podcasts': PODS, 'meta': base.META, 'lib': base.LIB, 'mods': mods, 'qs': qs, 'cards': cards, 'terminos': base.TERMINOS, 'orden': base.ORDEN}
data_js = json.dumps(DATA, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
data_js = re.sub(r'(\d) (%|SMMLV|km|ha\b|m³|L/s)', '\\1\u00a0\\2', data_js)  # que «1 %» no se parta en dos líneas

# ---- ensamblar ----
src = os.path.join(ROOT, 'src'); dist = os.path.join(ROOT, 'dist')
shutil.rmtree(dist, ignore_errors=True); os.makedirs(os.path.join(dist, 'icons'))
fs = os.path.join(ROOT, 'node_modules/@fontsource')
def b64(p): return 'data:font/woff2;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
css = open(os.path.join(src, 'styles.css')).read()
css = css.replace('__FONT_BALOO__', b64(f'{fs}/baloo-2/files/baloo-2-latin-800-normal.woff2'))
for w in ('400', '700', '800'): css = css.replace(f'__FONT_N{w}__', b64(f'{fs}/nunito/files/nunito-latin-{w}-normal.woff2'))
js = open(os.path.join(src, 'app.js')).read()
html = open(os.path.join(src, 'index.html')).read()
html = html.replace('__CSS__', css).replace('/*@@DATA@@*/null', data_js).replace('__JS__', js)
open(os.path.join(dist, 'index.html'), 'w').write(html)
ver = hashlib.sha1(html.encode()).hexdigest()[:10]
open(os.path.join(dist, 'sw.js'), 'w').write(open(os.path.join(src, 'sw.js')).read().replace('__VERSION__', ver))
manifest = {'name': 'Estudio CAR · CNSC', 'short_name': 'Estudio CAR', 'description': 'Preparación del concurso CNSC de la CAR Cundinamarca (OPEC 250015 y 250013), sin internet.',
            'start_url': './index.html#inicio', 'scope': './', 'display': 'standalone', 'orientation': 'portrait', 'background_color': '#EAF6FF', 'theme_color': '#2F7FD1', 'lang': 'es-CO',
            'icons': [{'src': 'icons/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'icons/icon-512.png', 'sizes': '512x512', 'type': 'image/png'},
                      {'src': 'icons/maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}]}
json.dump(manifest, open(os.path.join(dist, 'manifest.webmanifest'), 'w'), ensure_ascii=False, indent=1)

# íconos
from PIL import Image, ImageDraw
def icon(size, mask=False):
    S = 4 * size; im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if mask: d.rectangle([0, 0, S, S], fill='#8FD0FF')
    else: d.rounded_rectangle([0, 0, S - 1, S - 1], radius=S // 5, fill='#8FD0FF', outline='#111536', width=S // 32)
    sc = 0.62 if mask else 0.78; cx = S / 2; top = S * (0.5 - sc / 2); h = S * sc; w = h * 0.72; ink = S // 40
    pts = [(cx, top)]
    import math
    for i in range(0, 181, 6):
        a = math.radians(i); pts.append((cx + (w / 2) * math.cos(math.radians(0)) * 0, 0))
    # gota: triángulo superior + círculo inferior
    r = w / 2; cy = top + h - r
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill='#2F7FD1', outline='#111536', width=ink)
    d.polygon([(cx, top), (cx - r * 0.93, cy - r * 0.35), (cx + r * 0.93, cy - r * 0.35)], fill='#2F7FD1')
    d.line([(cx, top), (cx - r * 0.93, cy - r * 0.37)], fill='#111536', width=ink); d.line([(cx, top), (cx + r * 0.93, cy - r * 0.37)], fill='#111536', width=ink)
    d.arc([cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55], 100, 170, fill='white', width=ink * 2)
    # check de aprobado
    d.line([(cx - r * 0.35, cy + r * 0.05), (cx - r * 0.05, cy + r * 0.35), (cx + r * 0.45, cy - r * 0.3)], fill='#FFC93C', width=ink * 3, joint='curve')
    return im.resize((size, size), Image.LANCZOS)
icon(192).save(os.path.join(dist, 'icons/icon-192.png')); icon(512).save(os.path.join(dist, 'icons/icon-512.png')); icon(512, True).save(os.path.join(dist, 'icons/maskable-512.png'))
os.makedirs(os.path.join(dist, 'audio'))
for p in PODS: shutil.copy(os.path.join(PODDIR, p['f']), os.path.join(dist, 'audio', p['f']))
open(os.path.join(dist, '.nojekyll'), 'w').write('')
shutil.copy(os.path.join(ROOT, 'src', 'README.md'), os.path.join(ROOT, 'dist', 'README.md'))
print('dist listo:', round(os.path.getsize(os.path.join(dist, 'index.html')) / 1024), 'KB · versión', ver)
