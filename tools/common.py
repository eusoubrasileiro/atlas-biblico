"""Shared helpers for every atlas: projection, cache, smoothing.

Projection: equirectangular, 1000 units per degree of latitude (about 9 units per km), and
KX = 1000*cos(mid-latitude) units per degree of longitude. The page uses the same formula, so
everything in map units lines up with the browser. Each atlas sets its own LAT1/LON0/KX in config.
"""
import json, os, math, importlib, numpy as np

CACHE = os.path.expanduser('~/.cache/atlas-biblico')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(CACHE, exist_ok=True)


def load_config(name):
    return importlib.import_module(f'{name}.config')


class Proj:
    def __init__(self, cfg):
        self.lat0, self.lat1, self.lon0, self.lon1 = cfg.LAT0, cfg.LAT1, cfg.LON0, cfg.LON1
        self.kx = cfg.KX
        self.W = (self.lon1 - self.lon0) * self.kx
        self.H = (self.lat1 - self.lat0) * 1000

    def P(self, la, lo):
        return ((lo - self.lon0) * self.kx, (self.lat1 - la) * 1000)

    def inv(self, x, y):
        return (self.lat1 - y / 1000, self.lon0 + x / self.kx)

    def LL(self, lst):
        return [self.P(la, lo) for la, lo in lst]


def catmull(pts, n=8, closed=False):
    """Uniform Catmull-Rom through control points: smooth borders that still pass the landmarks."""
    pts = [np.array(p, float) for p in pts]
    if len(pts) < 3:
        return [tuple(p) for p in pts]
    ext = [pts[-1]] + pts + [pts[0], pts[1]] if closed else [2 * pts[0] - pts[1]] + pts + [2 * pts[-1] - pts[-2]]
    out = []
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        for t in np.linspace(0, 1, n, endpoint=False):
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3)))
    if not closed:
        out.append(tuple(pts[-1]))
    return out


def svgpath(geom, tol=0.6, minA=40):
    """Polygon/MultiPolygon -> SVG path string (evenodd), map units, 1 decimal."""
    out = []
    for p in getattr(geom, 'geoms', [geom]):
        if p.geom_type != 'Polygon' or p.area < minA:
            continue
        for r in [p.exterior] + list(p.interiors):
            c = list(r.simplify(tol).coords)
            out.append('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in c) + 'Z')
    return ''.join(out)


def linepath(coords, tol=0.5):
    from shapely.geometry import LineString
    c = list(LineString(coords).simplify(tol).coords)
    return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in c)


def label_point(geom):
    from shapely.ops import polylabel
    p = max(getattr(geom, 'geoms', [geom]), key=lambda q: q.area)
    l = polylabel(p, 2.0)
    return [round(l.x, 1), round(l.y, 1)]


def jdump(obj, path):
    with open(path, 'w') as f:
        json.dump(obj, f, ensure_ascii=False, separators=(',', ':'))
