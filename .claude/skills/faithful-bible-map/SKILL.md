---
name: faithful-bible-map
description: Build or extend an interactive, printable Bible atlas in this repo (one book or period per folder) that is faithful to the biblical text and to archaeology, bilingual PT/EN, and good enough to print for a family. Use when asked for a new Bible map or atlas, a new layer or journey on an existing one, or Bible map prints.
---

# Faithful Bible maps

Every atlas here is one self-contained page (`<book>/index.html`): relief images, geometry, places, journeys and the PT/EN text are embedded in one `const DATA=` object, and the shared engine `tools/engine/atlas.html` draws it. `samuel/` predates the engine (frozen v1 page, edit in place); `genesis/` and every new atlas are built by `tools/<atlas>/build.py`.

## 1. Research before drawing

1. Read the book and list every place, journey, people and period it needs. Ask: what would a family reading this book want to see on a map?
2. Compare at least three classic Christian atlases or study-Bible maps for the same subject (ESV Study Bible maps, Zondervan/NIV atlas, Carta Bible Atlas, Rasmussen, KnowingTheBible, Bible Mapper, Biblical Studies Press). Note where they agree (draw it plainly) and where they disagree (show it as uncertain, and name both views in the text).
3. Place coordinates come from OpenBible.info (`github.com/openbibleinfo/Bible-Geocoding-Data`, `data/ancient.jsonl`; take the best-scored identification; record its certainty as sure, likely or uncertain). When OpenBible has nothing, use a scholarly identification and say so in a comment.
4. Disputed questions get their alternatives on the map, never one silent choice. Examples in Genesis: Ur (Tell el-Muqayyar vs Şanlıurfa), Sodom (Bab edh-Dhra vs Tall el-Hammam), the Ark (Ağrı Dağı, Cudi Dağı, Durupınar, all marked as traditions).
5. Use a conservative evangelical chronology for dates and note the later-dating view once in the timeline note.

## 2. Geography: real, not drawn by hand

- Relief: AWS Terrain Tiles (terrarium PNG), `tools/dem.py` resamples to the atlas projection (equirectangular, 1000 units per degree of latitude, about 9 units per km; KX = 1000·cos(mid-latitude)). Use zoom 8 for regions the size of the Near East and zoom 10–11 for Canaan. Draw a detailed relief for the core land on top of the world relief, with feathered edges.
- Colours match the Samuel palette (pale sage lowland, beige, tan, brown; snow above 4,300 m; sea #a9cde4). Tint deserts with Natural Earth desert polygons, minus green corridors along the great rivers, the delta and the Fayum.
- Sea from the elevation model (connected to seed points); lakes from Natural Earth, natural lakes only (never dam reservoirs such as Assad, Atatürk or Tharthar). Show ancient water where it differs: the Dead Sea at its older level, Lake Huleh, the Pelusiac branch of the Nile.
- Rivers: Natural Earth for the great rivers, OpenStreetMap Overpass for the named smaller ones, and the surveyed Jordan-valley set exported from the Samuel atlas (`~/.cache/atlas-biblico/samuel-vectors.json`). Clip rivers to land.
- Roads: well-attested ancient routes only (Way of the Sea, King's Highway, Way of Shur, Ridge Route, Euphrates and Tigris roads), dashed.

## 3. Territories: faithful outlines

- Draw from control points along the real boundary landmarks (named towns, rivers, ridges, the desert edge), smooth with Catmull-Rom (`common.catmull`), clip to land. Never use straight-edged polygons.
- Within one layer no two areas overlap: list them in priority order, and each later area loses what earlier ones hold (`build.py` does this).
- Separate what God gave or a text claims from what a people actually held. For the tribes, that means the allotment layer versus effective control (Judg 1). Unconquered ground gets a hatch.
- Each area carries its own text: who, where, the main refs, and how sure the identification is. Kinds (kingdom, tributary, kin, great power…) drive the legend and the line style.

## 4. Places, labels and journeys

- Every place keeps the same marker in every layer, so changing layer never makes cities disappear. Zoom alone decides which markers and names show (`cfg.tiers`), and the places on an active journey, the current chapter and the selected place are always shown.
- Labels are placed by priority (selected, chapter, journey, p1…p3) at the first of 8 measured positions that collides with nothing. Region names are italic and depend on zoom. An area label replaces a region label with the same name (`areas[id].hide`).
- Journeys follow probable roads through via-points (`VIA` in `struct.py`), not straight lines. When the Bible does not give the road, the step text says so.

## 5. Text (PT and EN)

- PT uses the Almeida Revista e Atualizada (ARA) names and abbreviations (Gn, Js, 1Sm, At, Hb); EN uses ESV names. Use SENHOR and LORD.
- Every reference must say what the text claims. A content brief (see `tools/genesis/content/` for the shape) can be given to a subagent, but check its ids, step counts and a sample of refs yourself.
- Text for a family: short, calm, exact, no speculation presented as fact.

## 6. The quality loop (run it until nothing is left to fix)

After every build, open the page in the chrome-devtools browser (isolated context) and screenshot it, then fix what you see and run the loop again:
1. Desktop 1400×900 and phone 400×860; light and dark; PT and EN.
2. Every layer at the whole-map view and zoomed into the core land. Check:
   - labels: no overlaps or clipped names, no doubled names;
   - colours: each pair easy to tell apart;
   - outlines: no gaps or overlaps between neighbours;
   - water: rivers flow on land, lakes are natural ones.
3. Each journey with "Steps": the path follows the roads and the numbers match the step list.
4. Read along: every chapter flies to its places; the references open the right chapter.
5. Print preview: portrait and landscape, current view and whole map. Check the automatic detail inset, the numbered places, the legend fitting the page, and the scale bar and north arrow.
6. Console: no errors.

Faithfulness review before calling it done: compare the result side by side with the reference atlases from step 1, check each uncertain identification is marked uncertain, and spot-check ten references against the Bible text.

## 7. Printing for the family

`tools/print_sheets.py <atlas> <sheets.json>` drives `window.atlas.sheet({...})` in headless Chrome, saves each A4 sheet as a PDF in `prints/`, and with `--print` sends them to the default printer (Epson L4360, colour, A4). Good family sheets are one clear story per page: the whole map with one or two journeys, or the core land with one layer, landscape for wide regions, and the steps page when children will follow the journey.

## 8. Publish

Add the atlas to the home page `ATLASES` list and to `README.md`, make a 1200×630 `preview.jpg` (screenshot of the PT page), commit with Andre's git identity (unset the bot's `GIT_AUTHOR_*` and `GIT_COMMITTER_*` variables), push, and check the GitHub Pages site.
