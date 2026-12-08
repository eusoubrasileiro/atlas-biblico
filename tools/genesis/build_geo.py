"""Relief images and water/river geometry for the Genesis atlas.

Inputs (cache): genesis-world-elev.npy, genesis-detail-elev.npy (tools/dem.py), Natural Earth 10m
(rivers, lakes, desert regions), OSM minor rivers (osm_rivers.json), samuel-vectors.json (the
Samuel atlas's surveyed Jordan-valley rivers, lakes and historic Dead Sea, in lat/lon).
Outputs (cache): genesis-relief-world.webp, genesis-relief-detail.webp, genesis-geo.json
"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import CACHE, Proj, svgpath, linepath, load_config
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
from shapely.geometry import shape, Polygon, MultiPolygon, LineString, box, mapping
from shapely.ops import unary_union
from shapely import affinity
import shapefile
from skimage import measure

cfg = load_config('genesis'); pj = Proj(cfg)
NE = os.path.join(CACHE, 'src/ne/')
D = cfg.DETAIL
DBOX = (pj.P(D['LAT1'], D['LON0']), pj.P(D['LAT0'], D['LON1']))  # (x0,y0),(x1,y1)

def to_map(geom):
    """lon/lat shapely geometry -> map units"""
    from shapely.ops import transform
    return transform(lambda lo, la, z=None: ((np.asarray(lo) - pj.lon0) * pj.kx, (pj.lat1 - np.asarray(la)) * 1000), geom)

def mask_poly(mask, px, ox=0, oy=0, smooth=1.2):
    """boolean raster (True = inside) -> polygon in map units"""
    m = ndi.gaussian_filter(mask.astype(float), smooth)
    cs = measure.find_contours(np.pad(m, 1), .5)
    polys = []
    for c in cs:
        if len(c) < 8: continue
        pts = [(ox + (x - 1 + .5) * px, oy + (y - 1 + .5) * px) for y, x in c]
        p = Polygon(pts).buffer(0)
        if p.area > (px * 3) ** 2: polys.append(p)
    # nested contours: even-odd via symmetric difference
    out = Polygon()
    for p in sorted(polys, key=lambda q: -q.area):
        out = out.symmetric_difference(p)
    return out

# ---------- sea ----------
W = np.load(f'{CACHE}/genesis-world-elev.npy'); PXW = cfg.PX_WORLD
Dt = np.load(f'{CACHE}/genesis-detail-elev.npy'); PXD = D['PX']
def sea_mask(e, px, ox, oy, seeds):
    low = e < -0.5
    lab, n = ndi.label(low)
    keep = set()
    for la, lo in seeds:
        x, y = pj.P(la, lo); i, j = int((y - oy) / px), int((x - ox) / px)
        if 0 <= i < e.shape[0] and 0 <= j < e.shape[1] and lab[i, j]: keep.add(lab[i, j])
    return np.isin(lab, list(keep))
SEEDS = [(33.5, 30.0), (34.5, 33.5), (32.4, 34.3), (28.6, 33.0), (28.4, 34.7), (29.3, 48.8), (38.3, 48.99), (39.6, 48.99), (40.5, 48.99), (36.0, 28.8)]
seaW = sea_mask(W, PXW, 0, 0, SEEDS)
(dx0, dy0), (dx1, dy1) = DBOX
seaD = sea_mask(Dt, PXD, dx0, dy0, [(32.4, 34.3), (31.0, 33.95), (33.3, 34.9)])
seaPw = mask_poly(seaW, PXW)
seaPd = mask_poly(seaD, PXD, dx0, dy0, smooth=1.5)
dbox = box(dx0, dy0, dx1, dy1)
sea = unary_union([seaPw.difference(dbox.buffer(-2)), seaPd.intersection(dbox.buffer(-2))]).buffer(1.5).buffer(-1.5)

# ---------- lakes ----------
r = shapefile.Reader(NE + 'ne_10m_lakes'); flds = [f[0] for f in r.fields[1:]]
KEEP = {'Sea of Galilee', 'Lake Sevan', 'Lake Urmia', 'Lake Tuz', 'Lake Van', 'Lake Hammar', 'Great Bitter Lake', 'Eğirdir', 'Beyşehir'}
lakes = []
for sr in r.iterShapeRecords():
    d = dict(zip(flds, sr.record))
    if d['name'] in KEEP and not (d['name'] == 'Sea of Galilee'):
        lakes.append(to_map(shape(sr.shape.__geo_interface__)))
SV = json.load(open(f'{CACHE}/samuel-vectors.json'))
for ring in SV['lakes']:  # historic Dead Sea, Galilee, Huleh (surveyed for the Samuel atlas)
    lakes.append(Polygon(pj.LL(ring[0])).buffer(0))
lakesU = unary_union(lakes)
water = unary_union([sea, lakesU])

# ---------- deserts (tint only) ----------
r = shapefile.Reader(NE + 'ne_10m_geography_regions_polys'); flds = [f[0] for f in r.fields[1:]]
des = []
for sr in r.iterShapeRecords():
    d = dict(zip(flds, sr.record))
    if d['FEATURECLA'] == 'Desert' or d['NAME'] in ('Libyan Plateau',):
        des.append(to_map(shape(sr.shape.__geo_interface__)))
SINAI = [(31.05, 32.6), (31.2, 33.5), (31.25, 34.2), (30.5, 34.55), (29.5, 34.9), (27.7, 34.3), (28.0, 33.6), (29.9, 32.6)]
ARABIA = [(31.0, 36.6), (31.5, 37.6), (32.6, 38.3), (33.3, 39.4), (33.0, 41.2), (31.5, 43.4), (30.6, 45.4), (29.9, 46.6), (29.4, 47.6), (27.4, 49.2), (27.4, 36.0), (29.6, 35.4), (30.6, 35.9)]
NEGEV = [(31.15, 34.3), (31.25, 34.95), (30.9, 35.35), (30.0, 35.15), (29.6, 34.95), (30.4, 34.55)]
des += [Polygon(pj.LL(SINAI)), Polygon(pj.LL(ARABIA)), Polygon(pj.LL(NEGEV))]
desert = unary_union(des)

# ---------- rivers ----------
rivers = []  # (key, width, coords in map units)
r = shapefile.Reader(NE + 'ne_10m_rivers_lake_centerlines'); flds = [f[0] for f in r.fields[1:]]
NEK = {'Nile': ('nile', 3), 'Rosetta Branch': ('nile', 2), 'Damietta Branch': ('nile', 2), 'Euphrates': ('euphrates', 3), 'Tigris': ('tigris', 3),
       'Shatt al-Arab': ('tigris', 3), 'Karkheh': ('karkheh', 1.6), 'Aras': ('aras', 1.6), 'Murat': ('euphrates', 1.6), 'Kızılırmak': ('halys', 1.6),
       'Qezel Uzan': ('', 1.2), 'Kura': ('', 1.4), 'Ceyhan': ('', 1.2), 'Atshan': ('', 1.1), 'Shatt al Hillah': ('euphrates', 1.4), 'Kelkit': ('', 1.1),
       'Sakarya': ('', 1.2), 'Talkheh': ('', 1), 'Büyük Menderes': ('', 1.1)}
for sr in r.iterShapeRecords():
    d = dict(zip(flds, sr.record)); n = d['name_en']
    if d['featurecla'] != 'River' or n not in NEK or n == 'Jordan': continue
    g = to_map(shape(sr.shape.__geo_interface__))
    for ls in getattr(g, 'geoms', [g]):
        rivers.append((NEK[n][0], NEK[n][1], list(ls.coords)))
osm = json.load(open(f'{CACHE}/src/osm_rivers.json'))['elements'] if os.path.exists(f'{CACHE}/src/osm_rivers.json') else []
OSMK = [('Khabur', 'khabur', 1.6), ('Habur', 'khabur', 1.6), ('Balikh', 'balikh', 1.6), ('Belih', 'balikh', 1.6), ('Orontes', 'orontes', 1.6), ('Asi', 'orontes', 1.6),
        ('Great Zab', 'zab', 1.6), ('Little Zab', 'zab2', 1.4), ('Diyala', 'diyala', 1.5), ('Litani', 'litani', 1.2), ('Barada', 'abana', 1.1), ('Karun', 'karun', 1.8)]
dboxLL = box(D['LON0'], D['LAT0'], D['LON1'], D['LAT1'])
for e in osm:
    t = e.get('tags', {}); n = t.get('name:en') or t.get('name') or ''
    k = next((kk for nm, kk, w in OSMK if nm.lower() in n.lower()), None)
    if not k or 'geometry' not in e: continue
    w = next(w for nm, kk, w in OSMK if kk == k)
    ll = [(p['lon'], p['lat']) for p in e['geometry']]
    if k in ('litani', 'abana') and LineString(ll).intersects(dboxLL): continue  # Samuel data has these
    rivers.append((k, w, [pj.P(la, lo) for lo, la in ll]))
for rv in SV['rivers']:  # Jordan valley and Canaan rivers, surveyed for Samuel
    for ring in rv['rings']:
        rivers.append((rv['k'] or '', rv['w'], pj.LL(ring)))
# ancient Pelusiac branch of the Nile (silted up; approximate course after Bietak)
PEL = [(30.56, 31.25), (30.575, 31.51), (30.70, 31.70), (30.787, 31.822), (30.90, 32.05), (30.96, 32.30), (31.04, 32.545)]
from common import catmull
rivers.append(('pelusiac', 1.8, catmull(pj.LL(PEL), 6)))

# merge OSM fragments of the same river into strokes after clipping to land
landclip = box(0, 0, pj.W, pj.H).difference(sea.buffer(-1))
outR = []
for k, w, c in rivers:
    if len(c) < 2: continue
    g = LineString(c).intersection(landclip)
    for ls in getattr(g, 'geoms', [g]):
        if ls.geom_type == 'LineString' and ls.length > 4:
            outR.append({'k': k, 'w': w, 'd': linepath(list(ls.coords), .8 if w >= 1.6 else 1.2)})

# ---------- relief ----------
def palette(e):
    stops = [(-450, (194, 201, 158)), (0, (190, 198, 152)), (100, (200, 201, 160)), (300, (211, 199, 163)), (600, (208, 192, 155)), (900, (202, 181, 145)),
             (1400, (193, 170, 137)), (2000, (181, 160, 134)), (2800, (170, 153, 134)), (3500, (186, 177, 168)), (4300, (232, 230, 226)), (5200, (246, 246, 244))]
    xs = [s[0] for s in stops]; out = np.zeros(e.shape + (3,))
    for c in range(3): out[..., c] = np.interp(e, xs, [s[1][c] for s in stops])
    return out

def raster(geom, shp, px, ox, oy):
    im = Image.new('L', (shp[1], shp[0]), 0); dr = ImageDraw.Draw(im)
    for p in getattr(geom, 'geoms', [geom]):
        if p.geom_type != 'Polygon' or p.is_empty: continue
        dr.polygon([((x - ox) / px, (y - oy) / px) for x, y in p.exterior.coords], fill=255)
        for h in p.interiors: dr.polygon([((x - ox) / px, (y - oy) / px) for x, y in h.coords], fill=0)
    return np.asarray(im) / 255.

def relief(e, px, ox, oy, zf, feather=0):
    e = e.astype(float)
    wat = raster(water, e.shape, px, ox, oy)
    land_e = np.where(wat > .5, np.maximum(e, 0), e)
    gy, gx = np.gradient(ndi.gaussian_filter(land_e, .7), px / 9 * 1000)  # metres per metre
    gx *= zf; gy *= zf
    slope = np.arctan(np.hypot(gx, gy)); asp = np.arctan2(-gx, gy)
    az, alt = np.radians(315), np.radians(45)
    hs = np.sin(alt) * np.cos(slope) + np.cos(alt) * np.sin(slope) * np.cos(az - asp - np.pi / 2)
    col = palette(e)
    dmask = ndi.gaussian_filter(raster(desert, e.shape, px, ox, oy), 18 * 4.6 / px)
    # irrigated strips stay green: near the big rivers and in the delta
    sand = np.array([228, 211, 172.])
    lowish = np.clip(1 - (e - 600) / 900, 0, 1)[..., None]
    col = col * (1 - .62 * dmask[..., None] * lowish) + sand * .62 * dmask[..., None] * lowish
    shade = np.clip(1 + .55 * (hs - .7), .55, 1.25)
    col = col * shade[..., None]
    depth = np.clip(-e / 2500, 0, 1)[..., None]
    seac = np.array([169, 205, 228.]) * (1 - depth * .18)
    w = ndi.gaussian_filter(wat, .6)[..., None]
    col = col * (1 - w) + seac * w
    rgb = np.clip(col, 0, 255).astype(np.uint8)
    if not feather: return Image.fromarray(rgb, 'RGB')
    a = np.ones(e.shape); f = feather
    ramp = lambda n: np.clip(np.arange(n) / f, 0, 1)
    a *= np.minimum(ramp(e.shape[1]), ramp(e.shape[1])[::-1])[None, :]
    a *= np.minimum(ramp(e.shape[0]), ramp(e.shape[0])[::-1])[:, None]
    return Image.fromarray(np.dstack([rgb, (a * 255).astype(np.uint8)]), 'RGBA')

# keep irrigated river corridors green: subtract buffers from desert before rendering
corr = unary_union([LineString(c).buffer(9 * (7 if k in ('nile', 'euphrates', 'tigris') else 3)) for k, w, c in rivers if k in ('nile', 'euphrates', 'tigris', 'khabur', 'balikh', 'orontes', 'karun', 'karkheh', 'diyala')])
delta = Polygon(pj.LL([(31.6, 29.8), (31.6, 32.4), (30.85, 32.3), (30.4, 31.6), (30.0, 31.25), (30.2, 30.6), (30.9, 29.8)]))
fay = Polygon(pj.LL([(29.6, 30.4), (29.6, 31.0), (29.1, 31.0), (29.1, 30.4)]))
desert = desert.difference(unary_union([corr, delta, fay]))

if __name__ == '__main__':
    zfW, zfD = 2.2, 1.6
    relief(W, PXW, 0, 0, zfW).save(f'{CACHE}/genesis-relief-world.webp', quality=78, method=6)
    relief(Dt, PXD, dx0, dy0, zfD, feather=70).save(f'{CACHE}/genesis-relief-detail.webp', quality=80, method=6)
    lakesL = [svgpath(p, .8, 30) for p in getattr(lakesU, 'geoms', [lakesU])]
    coast = []
    for p in getattr(sea, 'geoms', [sea]):
        for ring in [p.exterior] + list(p.interiors):
            ls = LineString(ring.coords).intersection(box(1, 1, pj.W - 1, pj.H - 1))
            for l in getattr(ls, 'geoms', [ls]):
                if l.geom_type == 'LineString' and l.length > 20: coast.append(linepath(list(l.coords), .7))
    json.dump({'coast': coast, 'lakes': [l for l in lakesL if l], 'rivers': outR,
               'land': mapping(box(0, 0, pj.W, pj.H).difference(water).simplify(20)),
               'dbox': [dx0, dy0, dx1, dy1]}, open(f'{CACHE}/genesis-geo.json', 'w'))
    print('rivers', len(outR), 'coast', len(coast), 'lakes', len(lakesL))
