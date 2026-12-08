# atlas-biblico

Andre's personal Bible-study maps, not AmiticIA work. Public repo, served by GitHub Pages from `main` at https://eusoubrasileiro.github.io/atlas-biblico/.

- One folder per atlas (`samuel/`), each a single self-contained `index.html`: data, relief image and code embedded, no build step. Edit the page itself; its data is the one `const DATA=` line in the script.
- Every atlas is bilingual (PT default for a Portuguese browser, EN), works at 400px width and in light and dark, and keeps the A4 print sheet working.
- A new atlas: add its folder with `index.html` and a 1200×630 `preview.jpg`, then one entry in `ATLASES` in the root `index.html` and one row in `README.md`.
- Every page credits OpenStreetMap (ODbL) and OpenBible.info (CC BY); keep those lines.
- Check a change in a real browser at 1400 and 400 px before pushing; Pages publishes on every push to `main`.
