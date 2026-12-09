# Cover images

| File | Size | For |
|---|---|---|
| `strata-cover-1500x1000.png` | 1500×1000 (3:2) | Devpost thumbnail and gallery |
| `strata-social-1280x640.png` | 1280×640 | GitHub social preview (Settings → General → Social preview) |
| `../../web/cover.png` | 1200×630 | Link previews of the viewer and docs (`og:image`) |

The drawing is invented: a section through twelve units (a wall, a pit cut into two layers, a hearth lens) and, beside it, their Harris matrix, with one contested claim (6 and 9, each recorded above the other) marked the way the viewer marks it. Colours are the viewer's period palette.

To redraw: put the fonts in `fonts/` (Source Serif 4 from google/fonts `ofl/sourceserif4`, saved as `SourceSerif4.ttf` and `SourceSerif4-Italic.ttf`; Lato Regular; DejaVu Sans Mono and its Bold), then

```sh
python3 make.py 1500 1000 cover.html          # or 1280 640, 1200 630
docker run --rm -e NODE_PATH=/usr/src/app/node_modules -v "$PWD":/c zenika/alpine-chrome:with-puppeteer \
  node /c/shot.js /c/cover.html 1500 1000 /c/cover.png
```
