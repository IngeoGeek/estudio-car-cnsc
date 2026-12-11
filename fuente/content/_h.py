# -*- coding: utf-8 -*-
"""Constructores compactos del contenido."""
BOTH = ['250015', '250013']
H = ['250015']
SAC = ['250013']

def Q(id, c, p, opts, n, art='', lib='', d=2, b=3, f='quesigue', r='', opec=BOTH, k='fun', v=True, fuente=''):
    assert 3 <= len(opts) <= 4, id
    o = [{'t': t, 'ok': i == 0, 'fb': fb} for i, (t, fb) in enumerate(opts)]
    return {'id': id, 'c': c, 'p': p, 'o': o, 'n': n, 'art': art, 'lib': lib, 'd': d, 'b': b, 'f': f, 'r': r,
            'opec': list(opec), 'k': k, 'v': v, 'src': 'claude-2026-12', 'fuente': fuente}

def C(f, r, ref=''):
    return {'f': f, 'r': r, 'ref': ref}

def L(id, t, md, rec='', trampa='', fuentes=(), v=True, tipo=''):
    return {'id': id, 't': t, 'md': md.strip(), 'rec': rec, 'trampa': trampa, 'fuentes': list(fuentes), 'v': v, 'tipo': tipo}

def T(t, *c):
    k = t.startswith('!')
    t = t.lstrip('!')
    node = {'t': t}
    if k: node['k'] = 1
    if c: node['c'] = [x if isinstance(x, dict) else T(x) for x in c]
    return node

def MOD(id, n, t, s, color, tipo, opec, fun, base, peso, micro, mapa, audio, qs, cards, comp=()):
    for i, q in enumerate(qs):
        q['m'] = id
    cs = []
    for i, c in enumerate(cards):
        c = dict(c); c['m'] = id; c['id'] = f'{id}c{i+1:02d}'; cs.append(c)
    return {'mod': {'id': id, 'n': n, 't': t, 's': s, 'color': color, 'tipo': tipo, 'opec': opec, 'fun': fun,
                    'base': base, 'peso': peso, 'micro': micro, 'mapa': mapa, 'audio': audio, 'comp': list(comp)},
            'qs': qs, 'cards': cs}

def MQ(id, c, p, ok, wrong, n, art='', lib='', d=2, b=4, f='mejor', r='', opec=BOTH, k='fun', v=True):
    """Pregunta estilo examen: caso largo + enunciado incompleto + 4 opciones que lo completan.
    ok = (texto, explicación); wrong = [(texto, por qué falla)] x3."""
    assert len(wrong) == 3, id
    assert d in (1, 2, 3), f'{id}: la dificultad va de 1 a 3'
    o = [{'t': ok[0], 'ok': True, 'fb': ok[1]}] + [{'t': t, 'ok': False, 'fb': fb} for t, fb in wrong]
    return {'id': id, 'c': c, 'p': p, 'o': o, 'n': n, 'art': art, 'lib': lib, 'd': d, 'b': b, 'f': f, 'r': r,
            'opec': list(opec), 'k': k, 'v': v, 'src': 'estilo-examen', 'est': 'mm'}
