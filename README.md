# Atlas Bíblico

Mapas interativos para ler a Bíblia, livro a livro, em português e inglês.

**Site:** https://eusoubrasileiro.github.io/atlas-biblico/

| Atlas | O que mostra |
|---|---|
| [1–2 Samuel](https://eusoubrasileiro.github.io/atlas-biblico/samuel/) | Relevo real, partilha das tribos e o que elas de fato ocupavam, reinos de Saul, Isbosete e Davi, viagens passo a passo, leitura capítulo a capítulo, impressão em A4 |

## Como está organizado

- `index.html`: a página inicial, com a lista de atlas.
- `<livro>/index.html`: cada atlas é um arquivo só, com os dados e o relevo embutidos. Abre direto no navegador, mesmo sem internet (só as fontes vêm do Google Fonts).
- `<livro>/preview.jpg`: a imagem que aparece quando o link é compartilhado.

## Fontes

- Relevo: Terrain Tiles (SRTM), da AWS Open Data.
- Rios: © colaboradores do OpenStreetMap ([ODbL](https://www.openstreetmap.org/copyright)).
- Identificação dos lugares: [OpenBible.info](https://www.openbible.info/geo/) (CC BY).
- Fronteiras das tribos e dos reinos: reconstruídas a partir de Josué 13–19, Juízes 1 e 1–2 Samuel. São aproximadas.
