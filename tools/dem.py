"""Download AWS Terrain Tiles (terrarium PNG) for a box and resample to an equirectangular grid.

usage: python dem.py <atlas> world|detail     -> ~/.cache/atlas-biblico/<atlas>-<part>-elev.npy
Elevation = R*256 + G + B/256 - 32768 (metres). Tiles cached per z/x/y.
"""
import sys, os, math, io, urllib.request, numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import CACHE, load_config, Proj

URL = 'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'


def tile_xy(lat, lon, z):
    n = 2 ** z
    x = (lon + 180) / 360 * n
    y = (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
    return x, y


def get_tile(z, x, y):
    p = f'{CACHE}/tiles/{z}/{x}/{y}.png'
    if not os.path.exists(p):
        os.makedirs(os.path.dirname(p), exist_ok=True)
        req = urllib.request.Request(URL.format(z=z, x=x, y=y), headers={'User-Agent': 'atlas-study/1.0'})
        data = urllib.request.urlopen(req, timeout=60).read()
        open(p, 'wb').write(data)
    a = np.asarray(Image.open(p).convert('RGB'), dtype=np.float64)
    return a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768


def grid(lat0, lat1, lon0, lon1, z, kx, px):
    """Elevation on a grid of map units (px units per pixel), same projection as the page."""
    W = int((lon1 - lon0) * kx / px); H = int((lat1 - lat0) * 1000 / px)
    xa, ya = tile_xy(lat1, lon0, z); xb, yb = tile_xy(lat0, lon1, z)
    tx0, ty0, tx1, ty1 = int(xa), int(ya), int(xb), int(yb)
    mos = np.zeros(((ty1 - ty0 + 1) * 256, (tx1 - tx0 + 1) * 256))
    for ty in range(ty0, ty1 + 1):
        for tx in range(tx0, tx1 + 1):
            mos[(ty - ty0) * 256:(ty - ty0 + 1) * 256, (tx - tx0) * 256:(tx - tx0 + 1) * 256] = get_tile(z, tx, ty)
    lons = lon0 + (np.arange(W) + .5) * px / kx
    lats = lat1 - (np.arange(H) + .5) * px / 1000
    fx = np.array([tile_xy(0, lo, z)[0] for lo in lons]) - tx0
    fy = np.array([tile_xy(la, 0, z)[1] for la in lats]) - ty0
    FX, FY = np.meshgrid(fx * 256 - .5, fy * 256 - .5)
    return ndi.map_coordinates(mos, [FY, FX], order=1, mode='nearest').astype(np.float32)


if __name__ == '__main__':
    atlas, part = sys.argv[1], sys.argv[2]
    cfg = load_config(atlas)
    if part == 'world':
        e = grid(cfg.LAT0, cfg.LAT1, cfg.LON0, cfg.LON1, cfg.Z_WORLD, cfg.KX, cfg.PX_WORLD)
    else:
        d = cfg.DETAIL
        e = grid(d['LAT0'], d['LAT1'], d['LON0'], d['LON1'], d['Z'], cfg.KX, d['PX'])
    np.save(f'{CACHE}/{atlas}-{part}-elev.npy', e)
    print(part, e.shape, 'min', e.min(), 'max', e.max())
