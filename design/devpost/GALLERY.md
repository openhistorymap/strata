# Devpost gallery

Ten images, 3:2. Screenshots are 3000×2000 (taken at 2× of a 1500×1000 window) from the live viewer at https://www.openhistorymap.org/strata/. Upload them in this order; the captions are ready to paste.

| # | File | Caption |
|---|---|---|
| 0 | `00-cover.png` | Strata: an excavation as one graph. A section drawing and its Harris matrix, with one contradiction marked. |
| 1 | `01-viewer-unit.png` | Kenan Tepe (3,280 units, 19,742 finds) loaded into Relate running as WebAssembly in the browser. Locus 1032: its excavator's note, its date bracket from the stratigraphy, and a period inversion the checks found. |
| 2 | `02-issues-loop.png` | Every check is Cypher, and every result is a node in the graph: 268 issues in the published record. Here, a loop of four loci in Area F, Trench 1, each recorded above the next. |
| 3 | `03-cypher-console.png` | Every panel is a query you can open. Why is Locus 7042 later than 7044? A shortestPath over the recorded relations: 7042 cuts 7029, which lies above 7044. |
| 4 | `04-ask-a-model-tools.png` | Ask a model: sign in with OpenRouter, pick a model, and it answers by querying the graph in your tab. Every call is shown with its Cypher and its result. |
| 5 | `05-ask-a-model-answer.png` | The answer cites units by path; each is a link into the matrix. |
| 6 | `06-converted-pyarchinit.png` | Your own matrices: pyArchInit's sample database converted with `strata convert`, checked, and opened from a local file. Nothing is uploaded. |
| 7 | `07-command-line.png` | The command line: convert a pyArchInit database (Extended Matrix connectors whose direction isn't certain are reported, not guessed), and ask the graph how two units relate, with the claim the record contradicts set aside. |
| 8 | `08-open-a-dataset.png` | Open a built-in dataset, one at a URL, or a file from your computer. Converts from ArchEd, Stratify, pyArchInit, Field Desktop, Harris Matrix Composer, DOT, GraphML and spreadsheets. |
| 9 | `09-docs-formats.png` | Documented: every format, tool, command and check, at openhistorymap.org/strata/docs. |

**About 4 and 5.** OpenRouter was simulated for these two shots: the tool calls ran for real against the graph in the page and show their real results, and the reply text was written from those results. Retake them with a real sign-in before submitting, or say so in the caption.

To retake the screenshots: `scratchpad/probe/gallery.js` in the session that made them (Puppeteer against the live site).
