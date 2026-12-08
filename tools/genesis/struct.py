"""Genesis atlas: places, journeys, label positions (language-neutral). Text lives in content/*.json.

Coordinates: OpenBible.info best identification unless noted. c = certainty of the identification
(sure / likely / uncertain); p = label priority (1 shows at whole-map scale, 3 only zoomed in).
k = city | mount | battle | region.
"""
SITES = [
    # Mesopotamia, Syria, Anatolia
    dict(id='ur', la=30.9622, lo=46.1044, p=1, k='city', c='likely'),        # Tell el-Muqayyar; Urfa tradition below
    dict(id='urfa', la=37.1478, lo=38.7844, p=3, k='city', c='uncertain'),   # Şanlıurfa: the northern "Ur" tradition
    dict(id='harran', la=36.8644, lo=39.0328, p=1, k='city', c='sure'),
    dict(id='babel', la=32.5433, lo=44.4222, p=1, k='city', c='sure'),
    dict(id='erech', la=31.3222, lo=45.6361, p=2, k='city', c='sure'),       # Uruk
    dict(id='accad', la=33.0256, lo=44.3919, p=3, k='city', c='uncertain'),  # Agade, not found
    dict(id='nineveh', la=36.3594, lo=43.1528, p=1, k='city', c='sure'),
    dict(id='calah', la=36.0981, lo=43.3289, p=3, k='city', c='sure'),       # Nimrud
    dict(id='asshur', la=35.4567, lo=43.2625, p=2, k='city', c='sure'),
    dict(id='mari', la=34.5497, lo=40.8889, p=2, k='city', c='sure'),        # not named in the Bible; key archive of the age
    dict(id='susa', la=32.1892, lo=48.2578, p=2, k='city', c='sure'),        # capital of Elam
    dict(id='carchemish', la=36.8297, lo=38.0150, p=3, k='city', c='sure'),
    dict(id='aleppo', la=36.1990, lo=37.1630, p=3, k='city', c='sure'),      # Halab, not named in Genesis
    dict(id='hamath', la=35.1365, lo=36.7500, p=3, k='city', c='sure'),
    dict(id='damascus', la=33.5111, lo=36.3064, p=1, k='city', c='sure'),
    dict(id='hobah', la=34.2500, lo=37.0667, p=3, k='city', c='uncertain'),
    dict(id='sidon', la=33.5610, lo=35.3719, p=2, k='city', c='sure'),
    dict(id='hattusa', la=40.0197, lo=34.6153, p=3, k='city', c='sure'),     # Hittite capital (later)
    # Ararat and the Ark traditions
    dict(id='ararat', la=39.7028, lo=44.2983, p=1, k='mount', c='uncertain'),   # Ağrı Dağı, 5137 m
    dict(id='cudi', la=37.3700, lo=42.3500, p=2, k='mount', c='uncertain'),     # Cudi Dağı, the older tradition
    dict(id='durupinar', la=39.4406, lo=44.2347, p=3, k='mount', c='uncertain'),
    # Egypt
    dict(id='on', la=30.1294, lo=31.3075, p=2, k='city', c='sure'),          # Heliopolis
    dict(id='memphis', la=29.8488, lo=31.2530, p=2, k='city', c='sure'),
    dict(id='rameses', la=30.7994, lo=31.8342, p=1, k='city', c='likely'),   # Qantir / Tell el-Dab'a (Avaris)
    # Canaan
    dict(id='shechem', la=32.2136, lo=35.2819, p=1, k='city', c='sure'),
    dict(id='bethel', la=31.9228, lo=35.2414, p=1, k='city', c='likely'),
    dict(id='ai', la=31.9169, lo=35.2611, p=3, k='city', c='likely'),
    dict(id='salem', la=31.7767, lo=35.2342, p=1, k='city', c='sure'),       # Salem / Moriah / Jerusalem
    dict(id='bethlehem', la=31.7043, lo=35.2076, p=2, k='city', c='sure'),   # Ephrath
    dict(id='hebron', la=31.5251, lo=35.1022, p=1, k='city', c='sure'),      # Kiriath-arba, Machpelah
    dict(id='mamre', la=31.5565, lo=35.1053, p=3, k='city', c='likely'),
    dict(id='beersheba', la=31.2447, lo=34.8408, p=1, k='city', c='sure'),
    dict(id='gerar', la=31.3821, lo=34.6065, p=2, k='city', c='likely'),
    dict(id='rehoboth', la=31.0311, lo=34.5658, p=3, k='city', c='uncertain'),
    dict(id='lahairoi', la=30.6875, lo=34.3333, p=3, k='city', c='uncertain'),
    dict(id='kadesh', la=30.6483, lo=34.4222, p=2, k='city', c='likely'),    # En-mishpat
    dict(id='elparan', la=29.5307, lo=35.0000, p=3, k='city', c='likely'),   # Elath
    dict(id='gaza', la=31.5040, lo=34.4644, p=2, k='city', c='sure'),
    dict(id='sodom', la=31.2487, lo=35.5230, p=2, k='city', c='uncertain'),  # Bab edh-Dhra (Tall el-Hammam is the other view)
    dict(id='gomorrah', la=31.1298, lo=35.5294, p=3, k='city', c='uncertain'),
    dict(id='zoar', la=31.0369, lo=35.4877, p=2, k='city', c='likely'),
    dict(id='siddim', la=31.2085, lo=35.4492, p=2, k='battle', c='uncertain'),
    dict(id='engedi', la=31.4617, lo=35.3897, p=3, k='city', c='likely'),    # Hazazon-tamar
    dict(id='karnaim', la=32.8042, lo=36.0158, p=3, k='city', c='likely'),   # Ashteroth-karnaim
    dict(id='ham', la=32.5142, lo=35.8124, p=3, k='city', c='likely'),
    dict(id='kiriathaim', la=31.5406, lo=35.6861, p=3, k='city', c='uncertain'),
    dict(id='dan', la=33.2490, lo=35.6520, p=2, k='city', c='sure'),         # Laish
    dict(id='dothan', la=32.4135, lo=35.2399, p=2, k='city', c='sure'),
    dict(id='mizpah', la=32.1185, lo=35.7770, p=3, k='mount', c='uncertain'),  # Galeed / Mizpah of Gilead
    dict(id='mahanaim', la=32.1858, lo=35.6867, p=2, k='city', c='likely'),
    dict(id='penuel', la=32.1870, lo=35.6921, p=3, k='city', c='likely'),
    dict(id='succoth', la=32.1966, lo=35.6212, p=2, k='city', c='likely'),
    dict(id='timnah', la=31.7848, lo=34.9103, p=3, k='city', c='likely'),
    dict(id='adullam', la=31.6517, lo=35.0017, p=3, k='city', c='likely'),
    dict(id='atad', la=31.9149, lo=35.5304, p=3, k='city', c='uncertain'),   # Abel-mizraim
    dict(id='bozrah', la=30.7458, lo=35.6039, p=3, k='city', c='likely'),
    # regions (area names; scale-dependent)
    dict(id='shinar', la=32.15, lo=45.05, p=1, k='region', c='sure'),
    dict(id='paddan', la=36.45, lo=39.55, p=1, k='region', c='likely'),
    dict(id='canaan', la=31.35, lo=35.05, p=1, k='region', c='sure'),
    dict(id='egypt', la=28.55, lo=31.05, p=1, k='region', c='sure'),
    dict(id='goshen', la=30.55, lo=31.75, p=2, k='region', c='likely'),
    dict(id='assyria', la=36.05, lo=43.85, p=2, k='region', c='sure'),
    dict(id='elam', la=31.85, lo=48.35, p=1, k='region', c='sure'),
    dict(id='urartu', la=38.95, lo=43.35, p=1, k='region', c='sure'),
    dict(id='aram', la=34.95, lo=38.05, p=2, k='region', c='likely'),
    dict(id='negev', la=30.85, lo=34.85, p=2, k='region', c='sure'),
    dict(id='shur', la=30.35, lo=33.20, p=2, k='region', c='likely'),
    dict(id='paran', la=29.85, lo=34.40, p=2, k='region', c='likely'),
    dict(id='seir', la=30.30, lo=35.50, p=2, k='region', c='sure'),
    dict(id='gilead', la=32.35, lo=35.86, p=3, k='region', c='sure'),
    dict(id='eden', la=30.85, lo=47.30, p=2, k='region', c='uncertain'),
    dict(id='kittim', la=35.05, lo=33.25, p=2, k='region', c='likely'),
]

# journeys: steps are site ids; VIA gives the probable path between two steps (lat, lon)
ROUTES = [
    dict(id='noah', c='#5b6b7a', steps=['ararat', 'babel']),
    dict(id='terah', c='#7b4fa0', steps=['ur', 'harran']),
    dict(id='abram', c='#c1272d', steps=['harran', 'damascus', 'shechem', 'bethel', 'memphis', 'bethel', 'mamre']),
    dict(id='kings', c='#30343b', steps=['karnaim', 'ham', 'kiriathaim', 'elparan', 'kadesh', 'engedi', 'siddim', 'dan', 'hobah', 'salem']),
    dict(id='abraham', c='#e07a1f', steps=['mamre', 'gerar', 'beersheba', 'salem', 'beersheba', 'hebron']),
    dict(id='hagar', c='#d2477a', steps=['mamre', 'lahairoi', 'mamre', 'beersheba', 'paran']),
    dict(id='servant', c='#0e8a7d', steps=['beersheba', 'harran', 'lahairoi']),
    dict(id='isaac', c='#2f7d32', steps=['lahairoi', 'gerar', 'rehoboth', 'beersheba']),
    dict(id='jacob', c='#1f5fbf', steps=['beersheba', 'bethel', 'harran', 'mizpah', 'mahanaim', 'penuel', 'succoth', 'shechem', 'bethel', 'bethlehem', 'hebron']),
    dict(id='joseph', c='#c99a12', steps=['hebron', 'shechem', 'dothan', 'on']),
    dict(id='toegypt', c='#9a6a35', steps=['hebron', 'beersheba', 'rameses', 'atad', 'hebron']),
]
EUPHRATES_UP = [(31.32, 45.65), (32.05, 45.05), (32.55, 44.42), (33.10, 44.05), (33.65, 42.85), (34.45, 41.10), (34.75, 40.70), (35.30, 40.15), (35.95, 39.05), (36.40, 39.05)]
HARRAN_DAMASCUS = [(36.83, 38.02), (36.20, 37.16), (35.80, 36.95), (35.14, 36.75), (34.73, 36.71), (34.10, 36.50)]
DAMASCUS_SHECHEM = [(33.15, 36.05), (32.75, 35.88), (32.35, 35.62), (32.20, 35.52)]
TO_EGYPT = [(31.53, 35.10), (31.25, 34.84), (30.95, 34.45), (30.85, 33.80), (30.75, 33.10), (30.62, 32.45), (30.55, 31.95), (30.25, 31.45), (30.13, 31.31)]
VIA = {
    'noah': {0: [(39.0, 43.9), (38.20, 43.25), (37.30, 42.70), (36.35, 43.15), (35.46, 43.26), (34.20, 43.85), (33.30, 44.30)]},
    'terah': {0: EUPHRATES_UP},
    'abram': {0: HARRAN_DAMASCUS, 1: DAMASCUS_SHECHEM, 3: TO_EGYPT, 4: TO_EGYPT[::-1], 5: [(31.70, 35.20)]},
    'kings': {0: [], 1: [(32.10, 35.80), (31.80, 35.78)], 2: [(31.10, 35.72), (30.70, 35.60), (30.10, 35.40)], 3: [(29.95, 34.95), (30.30, 34.60)], 4: [(31.00, 34.90), (31.30, 35.25)],
              6: [(31.60, 35.40), (31.90, 35.48), (32.30, 35.55), (32.80, 35.60)], 7: [(33.40, 35.95)], 8: [(33.80, 36.55)]},
    'abraham': {0: [(31.43, 34.85)], 2: [(31.50, 35.00)], 3: [(31.50, 35.00)]},
    'hagar': {0: [(31.25, 34.84), (30.95, 34.60)], 1: [(30.95, 34.60), (31.25, 34.84)], 3: [(30.20, 34.50)]},
    'servant': {0: [(31.53, 35.10), (31.93, 35.24), (32.21, 35.28), (32.20, 35.52), (32.35, 35.62), (32.75, 35.88), (33.15, 36.05), (33.51, 36.31)] + HARRAN_DAMASCUS[::-1], 1: [(33.51, 36.31), (33.15, 36.05), (32.35, 35.62), (31.93, 35.24), (31.25, 34.84)]},
    'isaac': {0: [(30.95, 34.45), (31.20, 34.55)]},
    'jacob': {0: [(31.53, 35.10)], 1: [(32.21, 35.28), (32.35, 35.62), (32.75, 35.88), (33.51, 36.31)] + HARRAN_DAMASCUS[::-1], 2: HARRAN_DAMASCUS + [(33.20, 36.20), (32.70, 36.00)], 6: [(32.20, 35.52)], 8: [(31.80, 35.22)]},
    'joseph': {1: [(32.30, 35.25)], 2: [(32.40, 34.95), (31.95, 34.75), (31.50, 34.45), (31.15, 34.10), (31.05, 33.40), (30.85, 32.55), (30.55, 31.95), (30.25, 31.45)]},
    'toegypt': {1: TO_EGYPT[2:6] + [(30.80, 32.30)], 2: [(30.85, 32.30), (31.00, 33.40), (31.15, 34.10), (30.90, 34.90), (30.60, 35.35), (30.95, 35.60), (31.40, 35.65)], 3: [(31.80, 35.45)]},
}

# territory layers: id -> (mode, kind). Geometry in areas.py; text in content.
MODES = ['none', 'nations', 'world', 'peoples']
AREAS = [
    # Genesis 10, the Table of Nations (kinds: japheth, ham, shem); off-map peoples are edge labels
    ('n_javan', 'nations', 'japheth'), ('n_gomer', 'nations', 'japheth'), ('n_tubal', 'nations', 'japheth'), ('n_togarmah', 'nations', 'japheth'), ('n_madai', 'nations', 'japheth'),
    ('n_mizraim', 'nations', 'ham'), ('n_canaan', 'nations', 'ham'), ('n_nimrod', 'nations', 'ham'),
    ('n_lud', 'nations', 'shem'), ('n_aram', 'nations', 'shem'), ('n_asshur', 'nations', 'shem'), ('n_arpachshad', 'nations', 'shem'), ('n_elam', 'nations', 'shem'), ('n_joktan', 'nations', 'shem'),
    # the world around 2000 BC (kinds: power, state, people)
    ('w_ur3', 'world', 'power'), ('w_egypt', 'world', 'power'), ('w_elam', 'world', 'state'), ('w_ashur', 'world', 'state'), ('w_mari', 'world', 'state'), ('w_ebla', 'world', 'state'),
    ('w_hurri', 'world', 'people'), ('w_anatolia', 'world', 'state'), ('w_amorites', 'world', 'people'), ('w_canaan', 'world', 'people'),
    # the patriarchs' neighbours, Genesis 12-50 (kinds: family, kin, land, power)
    ('p_goshen', 'peoples', 'family'), ('p_hittites', 'peoples', 'land'), ('p_canaanites', 'peoples', 'land'), ('p_philistines', 'peoples', 'land'), ('p_rephaim', 'peoples', 'land'),
    ('p_ammon', 'peoples', 'kin'), ('p_moab', 'peoples', 'kin'), ('p_edom', 'peoples', 'kin'), ('p_ishmael', 'peoples', 'kin'), ('p_midian', 'peoples', 'kin'), ('p_aram', 'peoples', 'kin'),
    ('p_egypt', 'peoples', 'power'),
]
# names of peoples beyond the map edge, per mode: (label id, lat, lon, rotation)
EDGE = {'nations': [('put', 29.2, 28.62, 0, 'start'), ('cush', 27.62, 32.2, 0, 'middle'), ('caphtor', 35.2, 28.62, 0, 'start'), ('magog', 40.66, 40.0, 0, 'middle'),
                    ('tiras', 40.66, 31.8, 0, 'middle'), ('sheba', 27.62, 44.0, 0, 'middle'), ('tarshish', 36.9, 28.62, 0, 'start')]}

# label positions for regions-of-the-world names and water names: [name index, lat, lon, rotation, size]
WATER_LABELS = [  # names in content: water[i]
    (0, 33.35, 32.10, 0, 16), (1, 29.35, 32.75, -58, 13), (2, 28.70, 34.68, -72, 13), (3, 28.95, 48.45, -50, 14),
    (4, 39.70, 48.72, -80, 14), (5, 38.60, 42.90, 0, 13), (6, 37.70, 45.35, -70, 13), (7, 31.35, 35.505, -90, 12.5),
    (8, 32.83, 35.59, 0, 11.5), (9, 36.15, 40.40, -38, 13), (10, 34.40, 43.75, -55, 13), (11, 28.40, 30.95, -80, 13),
    (12, 36.62, 39.10, -80, 11), (13, 36.10, 40.85, -60, 11), (14, 35.20, 36.45, -70, 11), (15, 32.45, 35.575, -84, 12),
    (16, 30.75, 32.28, -40, 11), (17, 39.40, 45.70, -18, 12), (18, 31.40, 47.85, -65, 12), (19, 33.85, 45.10, -50, 11),
    (20, 36.30, 44.10, -30, 11),
]
# 0 Great Sea, 1 Gulf of Suez, 2 Gulf of Aqaba, 3 Persian Gulf, 4 Caspian, 5 Lake Van, 6 Lake Urmia, 7 Salt Sea, 8 Chinnereth,
# 9 Euphrates, 10 Tigris, 11 Nile, 12 Balikh, 13 Khabur, 14 Orontes, 15 Jordan, 16 Pelusiac branch, 17 Aras, 18 Karun, 19 Diyala, 20 Great Zab

# ancient roads, drawn through these points (plus the Samuel atlas's surveyed roads in Canaan)
ROADS = [
    dict(k='euphrates', main=True, pts=EUPHRATES_UP[::-1] + [(36.83, 38.02)]),
    dict(k='harran', main=True, pts=[(36.86, 39.03), (36.83, 38.02), (36.20, 37.16), (35.80, 36.95), (35.14, 36.75), (34.73, 36.71), (34.10, 36.50), (33.51, 36.31)]),
    dict(k='tigris', main=True, pts=[(32.55, 44.42), (33.30, 44.30), (34.20, 43.85), (35.46, 43.26), (36.10, 43.33), (36.36, 43.15), (36.90, 42.10), (37.10, 40.80), (36.86, 39.03)]),
    dict(k='susa', main=False, pts=[(32.55, 44.42), (32.60, 45.60), (32.45, 46.70), (32.19, 48.26)]),
    dict(k='maris', main=True, pts=[(30.13, 31.31), (30.55, 31.95), (30.85, 32.55), (31.05, 33.40), (31.15, 34.10), (31.50, 34.45)]),
    dict(k='kings', main=True, pts=[(33.51, 36.31), (32.62, 36.10), (32.00, 35.85), (31.55, 35.78), (31.10, 35.72), (30.70, 35.60), (30.10, 35.40), (29.53, 35.00)]),
    dict(k='shur', main=False, pts=[(30.13, 31.31), (30.30, 32.30), (30.60, 33.40), (30.65, 34.40), (31.00, 34.75), (31.25, 34.84)]),
    dict(k='coastS', main=True, pts=[(33.56, 35.37), (34.30, 35.75), (34.86, 35.86), (35.50, 35.85), (36.20, 36.15), (36.83, 38.02)]),
]
ROAD_LABELS = [('euphrates', 35.20, 40.45, 28), ('harran', 35.55, 36.62, 75), ('tigris', 34.95, 43.45, 62), ('maris', 30.98, 33.10, -10),
               ('kings', 31.40, 35.95, 82), ('shur', 30.55, 33.85, -8), ('susa', 32.70, 46.20, 6)]
