# atlas-biblico

Andre's personal Bible-study maps, not AmiticIA work. Public repo, served by GitHub Pages from `main` at https://eusoubrasileiro.github.io/atlas-biblico/.

- One folder per atlas, each a single self-contained `index.html` (data, relief images and code embedded). `samuel/` is edited in place. `genesis/` and every new atlas are generated: edit `tools/engine/atlas.html` (shared engine) or `tools/<atlas>/` and rebuild with `tools/<atlas>/build.py` (venv `tools/.venv`; downloads cached in `~/.cache/atlas-biblico/`), never the generated page.
- Making or changing a map: follow `.claude/skills/faithful-bible-map/SKILL.md`, including its quality loop.
- Every atlas is bilingual (PT default for a Portuguese browser, EN), works at 400px width and in light and dark, and keeps the A4 print sheet working.
- A new atlas: its folder with `index.html` and a 1200×630 `preview.jpg`, one entry in `ATLASES` in the root `index.html`, one row in `README.md`.
- Commits carry Andre's git identity: unset the bot's `GIT_AUTHOR_*`/`GIT_COMMITTER_*` variables.
- Every page credits OpenStreetMap (ODbL) and OpenBible.info (CC BY); keep those lines.
- Check a change in a real browser at 1400 and 400 px before pushing; Pages publishes on every push to `main`.
