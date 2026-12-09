# Strata: demo video script

**Length: 1:55.** The hackathon asks for 1–2 minutes; a screen recording is fine. The voice-over is about 270 words, which is 140 words a minute: calm, not rushed. Every number in it is from the live data.

## Before recording

- [ ] Browser window at 1500×1000 (or record full screen at 1080p), zoom 100%, bookmarks bar hidden, no other tabs in view.
- [ ] Open https://www.openhistorymap.org/strata/ once beforehand, so the 14.5 MB graph is cached and loads in seconds on camera.
- [ ] Light theme for scenes 2–4, so the dark Claude Desktop scene stands out.
- [ ] **Sign in with OpenRouter beforehand** (Ask a model → Sign in) and have a few cents of credit. Do one rehearsal question; answers vary, so record two takes and keep the better one.
- [ ] Claude Desktop with the **v0.3.0** `strata.mcpb` installed (release page on GitHub). It works on its own copy, `~/Documents/Strata/strata.rl`, so nothing you do there touches the repo.
- [ ] A terminal in the repo with a large font, and `scavo.sqlite` (pyArchInit's sample database) in the working folder.
- [ ] Optional: if harris-mcp has been redeployed, tick **Also use harris-mcp** for scene 5.

## Script

| Time | On screen | Voice-over |
|---|---|---|
| **0:00–0:10** <br>1. The problem | The cover image (`design/cover/strata-cover-1500x1000.png`), slow zoom on the section drawing. | "Excavation destroys what it studies. What's left is the record: thousands of units, each saying what lies above it and below it. And those records contradict each other, in ways no spreadsheet will show you." |
| **0:10–0:28** <br>2. One graph | The viewer loading: the status line counts up, then Area F · Trench 1 appears. Click **Locus 1032**. Pause on the side panel: the note, then the date bracket. | "This is Kenan Tepe, a mound on the Tigris: 3,280 units and almost 20,000 finds from Open Context, as one Relate graph. It's running right here, in the browser, as WebAssembly. Pick a unit: its record, what's above and below it, and the date the stratigraphy allows." |
| **0:28–0:43** <br>3. Contradictions | **Issues** tab → **cycle** → the loop of Loci 1063, 1064, 1077, 1061. The four boxes light up in the matrix. | "Strata checks the whole record in Cypher, and each problem it finds becomes a node in the graph. That's 268 here. This one's a loop: four loci, each recorded above the next, all the way round. At least one of those records is wrong." |
| **0:43–0:55** <br>4. Every panel is a query | Click **Cypher** on a panel, or open the console and pick *"Why is Locus 7042 later than 7044?"*. Run it: one row, the chain. | "Every panel is a query you can open and change. Why is 7042 later than 7044? A shortest path through the records: it cuts 7029, which lies above 7044." |
| **0:55–1:18** <br>5. Ask a model | **Ask a model** → (already signed in) → type: *"What is wrong in the record of this trench, and which problem matters most?"* Let the tool calls appear; open the Cypher one for a second. Then the answer; click a unit link and the matrix jumps to it. | "Or just ask. Sign in with OpenRouter and pick any model. It answers by querying the graph in this tab with the page's own tools, and you can see every query it runs. Units in the answer link straight into the matrix. The key stays in your browser." |
| **1:18–1:35** <br>6. An agent that can't break the record | Claude Desktop with the Strata extension. Type: *"Record that Locus 7044 in Area F Trench 7 is later than 7042."* Show the refusal: the chain and the records that make it. | "For edits there's the Claude Desktop extension, with 21 tools on the same Relate file. Every change is checked inside a transaction. Ask it for something the record contradicts, and it rolls back and shows you the chain of records that rules it out." |
| **1:35–1:50** <br>7. Your own matrices | Terminal: `uv run strata convert scavo.sqlite`, and the output scrolls. Then drag `scavo.strata.json` onto the viewer: the **LOCAL FILE** chip, then the matrix. | "And it isn't just Kenan Tepe. Strata converts matrices from ArchEd, Stratify, pyArchInit, Field Desktop, Harris Matrix Composer, GraphML or a spreadsheet. It checks them, then opens them in the viewer, straight from your disk." |
| **1:50–1:55** <br>8. Close | The cover again, with the repo address. | "Strata. An excavation as one graph. It's on GitHub, open source." |

## If you need to cut to 90 seconds

Drop scene 4, and keep scene 7 to the terminal only (no drag and drop). That saves about 25 seconds.

**A rendered 90-second cut exists:** [`strata-demo-90s.mp4`](strata-demo-90s.mp4) (1920×1080, 30 fps, H.264, about 10 MB). It is captioned, with no voice-over and a silent audio track, so you can upload it as is or record narration over it. Its scenes:

| Time | Scene | What's real |
|---|---|---|
| 0:00 | Cover, slow zoom | — |
| 0:09 | Kenan Tepe in the live viewer; Locus 1032 and its date bracket | live site, real clicks |
| 0:23 | Issues → cycle → the loop of Loci 1063, 1064, 1077, 1061 | live site, real clicks |
| 0:36 | Ask a model: question, tool calls, answer, a unit link | live site and real tool calls; **OpenRouter simulated, reply text written from the real results** |
| 0:54 | The `propose_relation` MCP tool refusing 7044-above-7042, with the chain | real tool output, run on a copy of the store, shown as a terminal |
| 1:05 | `strata convert scavo.sqlite` | real output, replayed as typing |
| 1:12 | `scavo.strata.json` opened in the viewer from disk | live site, real file |
| 1:22 | End card: openhistorymap.org/strata, github.com/openhistorymap/strata | — |

Because the Ask scene is staged, either re-record it with a real sign-in (the scene is 18 seconds; swap it in any editor) or keep the caption honest in the Devpost text: "the model's reply in the video is staged; the tool calls are real."

## On-screen captions (optional)

Use these if you'd rather not narrate, or for a muted autoplay:

1. *Excavation destroys what it studies. The record is all that's left, and it contradicts itself.*
2. *Kenan Tepe: 3,280 units · 19,742 finds · one Relate graph, in the browser (WebAssembly)*
3. *Every check is Cypher. Every result is a node. 268 issues in the published record.*
4. *Every panel is a query.*
5. *Ask a model (OpenRouter): it queries the graph, and you see every query.*
6. *Claude Desktop: 21 MCP tools. Edits are checked in a transaction; contradictions are refused, with the evidence.*
7. *Bring your own matrix: ArchEd · Stratify · pyArchInit · Field Desktop · HMC · DOT · GraphML · spreadsheets*
8. *github.com/openhistorymap/strata*

## Fallback b-roll

If a live scene misbehaves on the day, the gallery screenshots in this folder cover scenes 2–7 and can be shown with a slow pan instead.
