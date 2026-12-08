"""Assemble genesis/index.html: geometry + structure + content -> DATA, engine template -> page.

usage: python genesis/build.py   (after dem.py and genesis/build_geo.py; content JSON in tools/genesis/content/)
"""
import sys, os, json, base64, math
HERE = os.path.dirname(os.path.abspath(__file__)); TOOLS = os.path.dirname(HERE); sys.path.insert(0, TOOLS)
import numpy as np
from common import CACHE, ROOT, Proj, catmull, svgpath, linepath, label_point, load_config
from shapely.geometry import Polygon, Point, shape, box, LineString
from shapely.ops import unary_union
from genesis import struct as S, areas as A

cfg = load_config('genesis'); pj = Proj(cfg); D = cfg.DETAIL
geo = json.load(open(f'{CACHE}/genesis-geo.json'))
land = shape(geo['land']).buffer(0)
r1 = lambda v: round(v, 1)

# ---- territories
def ring_poly(pts):
    return Polygon(catmull(pj.LL(pts), 10, closed=True)).buffer(0)
areas, inside, held = {}, {}, {}
# an area named like a region replaces that region's label while its layer is on
HIDE = {'n_aram': 'aram', 'n_asshur': 'assyria', 'n_elam': 'elam', 'n_mizraim': 'egypt', 'n_canaan': 'canaan', 'n_javan': 'kittim', 'w_egypt': 'egypt',
        'w_elam': 'elam', 'w_canaan': 'canaan', 'p_egypt': 'egypt', 'p_aram': 'paddan', 'p_edom': 'seir', 'p_goshen': 'goshen'}
order = list(A.AREAS)  # priority order
mode_of = {a: m for a, m, k in S.AREAS}
sites_xy = {s['id']: Point(*pj.P(s['la'], s['lo'])) for s in S.SITES if s['k'] != 'region'}
for aid in order:
    spec = A.AREAS[aid]
    rings = spec if isinstance(spec[0], list) else [spec]
    g = unary_union([ring_poly(r) for r in rings]).intersection(land)
    m = mode_of[aid]
    if m in held: g = g.difference(held[m].buffer(.5))
    g = unary_union([p for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon' and p.area > 400])
    held[m] = unary_union([held.get(m, Polygon()), g])
    areas[aid] = {'d': svgpath(g, .8, 400), 'lab': label_point(g)}
    if aid in HIDE: areas[aid]['hide'] = HIDE[aid]
    inside['a:' + aid] = [sid for sid, pt in sites_xy.items() if g.buffer(4).contains(pt)]

# ---- journeys
SITE = {s['id']: s for s in S.SITES}
legs = {}
for r in S.ROUTES:
    out = []
    for i in range(len(r['steps']) - 1):
        a, b = SITE[r['steps'][i]], SITE[r['steps'][i + 1]]
        via = S.VIA.get(r['id'], {}).get(i, [])
        pts = [(a['la'], a['lo'])] + list(via) + [(b['la'], b['lo'])]
        c = catmull(pj.LL(pts), 8) if len(pts) > 2 else pj.LL(pts)
        c = list(LineString(c).simplify(.6).coords)
        out.append([[r1(x), r1(y)] for x, y in c])
    legs[r['id']] = out

# ---- roads
SV = json.load(open(f'{CACHE}/samuel-vectors.json'))
roads = []
for rd in S.ROADS:
    roads.append({'k': rd['k'], 'main': rd['main'], 'd': linepath(catmull(pj.LL(rd['pts']), 8), .8)})
for rd in SV['roads']:
    for ring in rd['rings']:
        roads.append({'k': rd['k'] or '', 'main': rd['main'], 'd': linepath(pj.LL(ring), .8)})
roadlabels = [[k, *map(r1, pj.P(la, lo)), rot] for k, la, lo, rot in S.ROAD_LABELS]

# ---- labels
wlabels = [[i, la, lo, rot, f] for i, la, lo, rot, f in S.WATER_LABELS]
edge = {m: [[i, *map(r1, pj.P(la, lo)), rot, anc] for i, la, lo, rot, anc in v] for m, v in S.EDGE.items()}

# ---- land grid (for placing the print inset over the sea)
cell = 200; cols, rows = math.ceil(pj.W / cell), math.ceil(pj.H / cell)
bits = ''.join('1' if land.contains(Point((j + .5) * cell, (i + .5) * cell)) else '0' for i in range(rows) for j in range(cols))

# ---- content
C = {}
for f in ('content_sites.json', 'content_rest.json'):
    d = json.load(open(os.path.join(HERE, 'content', f)))
    for L in d: C.setdefault(L, {}).update(d[L])
U = json.load(open(os.path.join(HERE, 'ui.json')))
ids = [s['id'] for s in S.SITES]
chapters_struct = None
c_out, u_out, tt_out = {}, {}, {}
for L in ('en', 'pt'):
    c = C[L]
    assert [s['id'] for s in c['sites']] == ids, L
    assert [r['id'] for r in c['routes']] == [r['id'] for r in S.ROUTES], L
    for r, rs in zip(c['routes'], S.ROUTES):
        assert [x['site'] for x in r['steps']] == rs['steps'], (L, r['id'])
    assert len(c['chapters']) == 50
    if chapters_struct is None:
        chapters_struct = [[p for p in ch['places'] if p in SITE] for ch in c['chapters']]
    c_out[L] = {'sites': [{k: s[k] for k in ('name', 'modern', 'meaning', 'events')} for s in c['sites']],
                'routes': [{k: r[k] for k in ('name', 'ref', 'steps')} for r in c['routes']],
                'chapters': [{'book': 1, 'ch': ch['ch'], 'title': ch['title'], 'summary': ch['summary']} for ch in c['chapters']],
                'water': c['water'], 'regions': [], 'periods': {}}
    u = dict(U[L]); u.update({'tl': c['tl'], 'tlNote': c['tlNote'], 'sourcesText': c['sourcesText'], 'roads': c['roads']})
    u_out[L] = u
    tt_out[L] = {'terr': c['terr'], 'modes': c['modes'], 'kinds': c['kinds'], 'edge': c['edge']}

# ---- colours: one hue family per line in Gen 10; distinct hues elsewhere
COL = {'n_javan': '#17a3a0', 'n_gomer': '#3f6fd1', 'n_tubal': '#5c7fa3', 'n_togarmah': '#2b9bd8', 'n_madai': '#4f5fd0',
       'n_mizraim': '#e3a20f', 'n_canaan': '#c93a2c', 'n_nimrod': '#ea6a1c',
       'n_lud': '#86a826', 'n_aram': '#2f9a4c', 'n_asshur': '#8a5cc8', 'n_arpachshad': '#b07d1e', 'n_elam': '#9c2f6a', 'n_joktan': '#6f8f3a',
       'w_ur3': '#c4362f', 'w_egypt': '#e3a20f', 'w_elam': '#9c2f6a', 'w_ashur': '#8a5cc8', 'w_mari': '#17a3a0', 'w_ebla': '#3f6fd1',
       'w_hurri': '#5c7fa3', 'w_anatolia': '#9a6a35', 'w_amorites': '#8f8573', 'w_canaan': '#2f9a4c',
       'p_goshen': '#1f5fbf', 'p_hittites': '#9c2f6a', 'p_canaanites': '#5d5d5d', 'p_philistines': '#e3a20f', 'p_rephaim': '#8f8573',
       'p_ammon': '#ea6a1c', 'p_moab': '#9a6a35', 'p_edom': '#c4362f', 'p_ishmael': '#d6478c', 'p_midian': '#7a3fb0', 'p_aram': '#2f9a4c', 'p_egypt': '#e3a20f'}
modeAreas = {m: [[a, k] for a, mm, k in S.AREAS if mm == m] for m in S.MODES}

def webp_uri(p):
    return 'data:image/webp;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
dx0, dy0, dx1, dy1 = geo['dbox']
reliefs = [{'x': 0, 'y': 0, 'w': r1(pj.W), 'h': r1(pj.H), 'src': webp_uri(f'{CACHE}/genesis-relief-world.webp')},
           {'x': r1(dx0), 'y': r1(dy0), 'w': r1(dx1 - dx0), 'h': r1(dy1 - dy0), 'src': webp_uri(f'{CACHE}/genesis-relief-detail.webp')}]

DATA = {
    'cfg': {'store': 'genesisAtlas1', 'proj': {'lon0': pj.lon0, 'lat1': pj.lat1, 'kx': round(pj.kx, 4)},
            'mode0': 'nations', 'routes0': ['terah', 'abram', 'jacob'], 'modes': S.MODES, 'modeAreas': modeAreas, 'colors': COL,
            'kindStyle': {'japheth': [.24, 1.6, 0], 'ham': [.24, 1.6, 0], 'shem': [.24, 1.6, 0], 'power': [.26, 2.4, 0], 'state': [.2, 1.8, 0],
                          'people': [.12, 1.6, 1], 'family': [.34, 2.6, 0], 'kin': [.2, 1.8, 1], 'land': [.2, 1.8, 0]},
            'init': [39.2, 29.6, 29.2, 48.2], 'minorW': 1.6, 'farK': 4.5, 'whole': [40.75, 28.65, 27.55, 48.95], 'minW': 150,
            'tiers': {'region': [[6, 3], [14, 2]], 'label': [[1.7, 3], [6.5, 2]], 'marker': [[3.2, 3], [9, 2]]},
            'books': [{'name': 'Genesis', 'label': {'en': 'Genesis {c}', 'pt': 'Gênesis {c}'}}]},
    'mapw': r1(pj.W), 'maph': r1(pj.H), 'reliefs': reliefs,
    'geom': {'areas': areas, 'rivers': geo['rivers'], 'water': {'coast': geo['coast'], 'lakes': geo['lakes']}},
    'roads': roads, 'roadlabels': roadlabels, 'wlabels': wlabels, 'edge': edge, 'landgrid': {'cell': cell, 'cols': cols, 'rows': rows, 'bits': bits},
    'legs': legs, 'inside': inside,
    'struct': {'sites': S.SITES, 'routes': S.ROUTES and [{'id': r['id'], 'c': r['c'], 'hub': None, 'steps': r['steps']} for r in S.ROUTES], 'chapters': chapters_struct},
    'c': c_out, 'u': u_out, 'tt': tt_out,
}
tpl = open(os.path.join(TOOLS, 'engine', 'atlas.html')).read()
title = U['pt']['title']
search = ('An interactive Bible atlas of Genesis in English and Portuguese: Noah and the mountains of Ararat, the Table of Nations, '
          'Abraham from Ur and Harran to Canaan and Egypt, Isaac, Jacob and Joseph, on real shaded relief from Egypt to Ararat and Ur, '
          'with journeys, peoples, chapter-by-chapter reading and A4 printing.')
og = ('<meta property="og:title" content="Atlas de Gênesis: os patriarcas">\n'
      '<meta property="og:description" content="Mapa interativo de Gênesis: Noé e o Ararate, as nações de Gênesis 10, Abraão de Ur a Canaã e ao Egito, Isaque, Jacó e José. Imprime em A4.">\n'
      '<meta property="og:image" content="https://eusoubrasileiro.github.io/atlas-biblico/genesis/preview.jpg">\n<meta property="og:type" content="website">')
html = tpl.replace('__TITLE__', title, 1).replace('__SEARCH__', search, 1).replace('__OG__', og, 1)
js = json.dumps(DATA, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
assert html.count('const DATA=__DATA__;') == 1
html = html.replace('const DATA=__DATA__;', 'const DATA=' + js + ';', 1)
out = os.path.join(ROOT, 'genesis', 'index.html'); os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w').write(html)
print(out, len(html), 'areas', len(areas), {k: len(v) for k, v in legs.items()})
