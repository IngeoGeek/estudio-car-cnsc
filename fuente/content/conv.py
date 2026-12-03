# -*- coding: utf-8 -*-
"""Aplica la conversión al estilo examen a las preguntas de 3 opciones."""
import re
from conv_a import C as A
from conv_b import C as B
from conv_c import C as Cc
from conv_d import C as D
CONV = {}
for d in (A, B, Cc, D): CONV.update(d)

KEEP = re.compile(r'^(CAR|ANLA|IRCA|PUEAA|RUIA|POMCA|DBO5|DQO|SST|PQRSD|SAC|IDEAM|UNGRD|DAX|RLS|WFS|WMS|PDF|HAVING|WHERE|ORDER|GROUP|Ley|Decreto|Ministerio|Procuraduría|Personería|Dimar|Fiscalía|Policía|Distrito|Superintendencia|CORPOGUAVIO|Escazú|ISO|SIG|EOT|POT|=)')
SI = [('No está en lo cierto: ', 'no tiene razón, porque '), ('Está en lo cierto, porque ', 'tiene razón, porque '),
      ('Está parcialmente en lo cierto: ', 'solo tiene razón en parte, porque '),
      ('No lo está: ', 'no tiene razón, porque '), ('No lo está, porque ', 'no tiene razón, porque '), ('No lo está, pero ', 'no tiene razón, pero '),
      ('Lo está a medias: ', 'solo tiene razón en parte, porque '), ('Lo está: ', 'tiene razón, porque '), ('Lo está, porque ', 'tiene razón, porque '),
      ('Lo está solo si ', 'solo tiene razón si '), ('Lo está mientras ', 'tiene razón mientras '), ('Lo está si ', 'tiene razón si '),
      ('Sí: ', 'tiene razón, porque '), ('Sí, ', 'tiene razón, '), ('No: ', 'no tiene razón, porque '), ('No, ', 'no tiene razón, ')]

def low(t):
    t = t.strip()
    if not t or KEEP.match(t) or t[:1].isdigit(): return t
    return t[0].lower() + t[1:]

def norm(t, mode):
    t = t.strip()
    if mode == 'si':
        for a, b in SI:
            if t.startswith(a): t = b + t[len(a):]; break
    if mode in ('', 'si') and t.startswith('Que '): t = t[4:]
    if mode == 'que' and not t.lower().startswith('que '): t = 'que ' + low(t)
    t = low(t)
    return t.rstrip('.')

def apply(q):
    x = CONV.get(q['id'])
    if not x: return False
    lead, mode, extra, over = x
    for i, o in enumerate(q['o']):
        o['t'] = norm(over[i], 'raw') if i in over else norm(o['t'], mode)
    q['o'].append({'t': extra[0].rstrip('.'), 'ok': False, 'fb': extra[1]})
    q['p'] = lead
    q['est'] = 'mm'
    return True
