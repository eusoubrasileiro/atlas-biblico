# Atlas Bíblico

Mapas interativos para ler a Bíblia, livro a livro, em português e inglês.

**Site:** https://eusoubrasileiro.github.io/atlas-biblico/

| Atlas | O que mostra |
|---|---|
| [Gênesis: os patriarcas](https://eusoubrasileiro.github.io/atlas-biblico/genesis/) | Do Egito ao Ararate e a Ur: as nações de Gênesis 10, o mundo por volta de 2000 a.C., os vizinhos dos patriarcas, as viagens de Abraão, Isaque, Jacó e José, leitura dos 50 capítulos, impressão em A4 |
| [1–2 Samuel](https://eusoubrasileiro.github.io/atlas-biblico/samuel/) | Relevo real, partilha das tribos e o que elas de fato ocupavam, reinos de Saul, Isbosete e Davi, viagens passo a passo, leitura capítulo a capítulo, impressão em A4 |

## Como está organizado

- `index.html`: a página inicial, com a lista de atlas.
- `<livro>/index.html`: cada atlas é um arquivo só, com os dados e o relevo embutidos. Abre direto no navegador, mesmo sem internet (só as fontes vêm do Google Fonts).
- `<livro>/preview.jpg`: a imagem que aparece quando o link é compartilhado.
- `tools/`: o que gera os atlas novos (relevo, rios, geometria, montagem). `tools/engine/atlas.html` é o motor comum; cada atlas tem `tools/<livro>/build.py`. O atlas de Samuel é anterior ao motor e é editado direto na página.
- `prints/`: folhas A4 para imprimir (`tools/print_sheets.py prints/familia.json --print`).
- `.claude/skills/faithful-bible-map/`: o método para fazer mapas bíblicos fiéis, para os agentes.

## Fontes

- Relevo: Terrain Tiles (SRTM), da AWS Open Data.
- Rios: © colaboradores do OpenStreetMap ([ODbL](https://www.openstreetmap.org/copyright)) e Natural Earth (domínio público).
- Identificação dos lugares: [OpenBible.info](https://www.openbible.info/geo/) (CC BY).
- Fronteiras das tribos e dos reinos: reconstruídas a partir de Josué 13–19, Juízes 1 e 1–2 Samuel. Povos de Gênesis: identificações usuais dos atlas bíblicos. Tudo aproximado.
