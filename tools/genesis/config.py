"""Genesis / patriarchs atlas: the world from the Nile delta to Ararat and Ur."""
import math
LAT0, LAT1 = 27.5, 40.8
LON0, LON1 = 28.6, 49.0
KX = 1000 * math.cos(math.radians(34.0))
Z_WORLD = 8                       # terrain tiles zoom for the whole map (~0.5 km/px)
PX_WORLD = 4.6                    # map units per relief pixel (whole map)
# Canaan in more detail, drawn over the world relief with feathered edges
DETAIL = dict(LAT0=29.9, LAT1=33.6, LON0=33.9, LON1=36.75, Z=10, PX=1.3)
