## Inspiration

Excavation destroys what it studies. Once a layer is dug away, the only thing left of it is the record: a sheet per stratigraphic unit saying *this lies above 17, 49 and 53; it is cut by 29*. Put those statements together and you get a directed graph, the **Harris matrix**, and the chronology of the whole site is paths through it.

In practice that graph is almost never treated as a graph. It is drawn by hand after the season from paper and spreadsheets, and the tools that hold it can draw it but can't be queried. Contradictions between records turn up late or never. I had already written [harris-mcp](https://github.com/openhistorymap/harris-mcp) for Open History Map, which reads the common Harris-matrix formats but keeps everything in memory and forgets it when it stops. "Harris matrices, properly" was on the organisers' list of ideas, and nobody had taken the archaeology lane. Relate's single-file mode looked like what an excavation archive actually is: **one document**, deposited, cited, copied to a laptop with no network, handed to the next specialist.

So: put a real excavation into one Relate file, do the stratigraphic reasoning in Cypher, and let people and agents ask it questions.

## What it does

**Strata** holds the full published record of **Kenan Tepe**, a mound on the Upper Tigris dug from 1998 to 2007 and published openly on Open Context. That's 3,280 units, 14,576 recorded relations and 19,742 finds in `data/strata.rl`. Every find is connected to its layer, the layers above and below it, its period and its site.

- **Checks** run as Cypher and store each result in the graph as an `:Issue` node. They found **268 problems in the published record**: units recorded both above and below each other, loops of four loci each "above" the next, a Late Chalcolithic unit lying over an Early Bronze Age one. On that last one, the excavator's own note says the bricks *"may have been ancient trash"*: redeposited material, which the graph flagged without being told to look for it.
- **Questions** archaeologists ask every day are one query each: *what does this pit seal? why is this floor later than that wall? what's the date bracket for this burial? where did this bone come from?*
- **A browser viewer** at [openhistorymap.org/strata](https://www.openhistorymap.org/strata/) runs the same graph (23,432 nodes, 40,796 relationships) in Relate's WebAssembly build in your tab. Every panel has a link to the Cypher query behind it.
- **Ask a model**: sign in with OpenRouter and any tool-using model answers by querying the graph in the tab. You see every query it runs, and units in the answer link into the matrix.
- **Agents** get 21 MCP tools (Claude Desktop extension, Claude Code) and 9 WebMCP tools in the page. Edits are **checked inside a Relate transaction**: a claim that contradicts the record is rolled back, and the agent gets back the chain of records that rules it out.
- **Your own matrices:** `strata convert` reads ArchEd/Stratify, pyArchInit, Field Desktop, Harris Matrix Composer, Graphviz/yEd and spreadsheets, checks them, and opens them in the viewer straight from your disk.

## How I built it

**The model.** A stratigraphic unit is a `:Context`. `(a)-[:ABOVE]->(b)` means *a is later than b*. Every edge keeps which verbs were recorded (above, cuts, fills, seals) and which unit records state it, with their Open Context URIs, so any conclusion can be traced back to the sheets that support it. Finds hang off contexts, contexts off trenches and sites, and periods, phases, issues and the edit history are all nodes in the same file.

Formally the matrix is a graph $G = (U, E)$, with $(a, b) \in E$ when $a$ is recorded as later than $b$. It is only a usable chronology if $G$ is acyclic, and most of the work is about what to do when it isn't.

**Matrix rows** come from peeling the graph one layer per Cypher statement (Kahn's algorithm):

$$
\operatorname{depth}(u) =
\begin{cases}
0 & \text{if nothing lies above } u,\\
1 + \max\limits_{(a,u)\in E} \operatorname{depth}(a) & \text{otherwise.}
\end{cases}
$$

Kenan Tepe comes out at 37 layers.

**Date brackets** are variable-length traversals. A unit can't be earlier than anything it seals, or later than anything sealing it:

$$
\mathrm{TPQ}(u) = \max_{d \,:\, u \to^{+} d} \operatorname{start}(d), \qquad
\mathrm{TAQ}(u) = \min_{a \,:\, a \to^{+} u} \operatorname{end}(a),
$$

and the record is consistent for $u$ only if $\mathrm{TPQ}(u) \le \mathrm{TAQ}(u)$. A unit whose recorded period falls outside that interval is exactly the "ancient trash" case.

**Drawing** a Harris matrix means drawing the transitive reduction. An edge $(a,b)$ is flagged redundant when a longer path $a \to c \to^{+} b$ already implies it.

**The stack:**

- **Python** with the `relate-db` package, managed with `uv`, a CLI, and a FastMCP server.
- **Format readers** reused from harris-mcp.
- **A static viewer** in plain JavaScript on GitHub Pages: Relate's WASM build runs in a Web Worker, an SVG Harris-matrix layout, a Cypher console, WebMCP registration and the OpenRouter chat loop.
- **A Claude Desktop extension** (`.mcpb`) built by CI on every tag.

A full rebuild (import plus every check) takes about 20 seconds, and every question answers in milliseconds.

## Challenges

- **The record contradicts itself, so the graph isn't a DAG.** Topological layering, date brackets and transitive reduction all assume no cycles, and the published Kenan Tepe record has plenty. I couldn't just drop edges: which record is wrong is the archaeologist's call. So the checks find reciprocal claims and longer loops (pattern matching plus `shortestPath`), retype the weaker claim as `:CONTESTED` with its evidence kept, and run the chronology on the clean DAG that remains. When an archaeologist settles a dispute, the losing claim becomes `:REJECTED`. It is never deleted.
- **Unbounded traversals.** Enumerating every `[:ABOVE*]` path is slow on a 14,000-edge graph, so the layering became iterative peeling, and "how are these two related" became `shortestPath`.
- **The same graph in the browser.** The WASM build can't open a `.rl` file, so `strata export-web` writes every node and relationship to JSON. The page loads the matrix first (about 5 s) and streams the finds in behind it. Getting that fast meant measuring: `CREATE` with literal properties was about 4× faster than `SET n = map`. A `COUNT {}` subquery over a variable-length pattern hung in WASM, so the page uses `collect(DISTINCT …)` instead.
- **Making edits safe for agents.** The pattern that worked is *write, then check inside the same transaction*. The proposed edge is created, the cycle and inversion checks run against the graph as it would be, and the transaction either commits with its `:Edit` log entry or rolls back, returning the chain that forbids it. Nothing half-applied can reach the file.
- **Messy identifiers.** Locus numbers repeat across trenches, so every unit is keyed by its path (`Area F/Trench 7/Locus 7042`).
- **Never guessing.** Relation words arrive in five languages ("Copre", "Tagliato da", "Wird geschnitten", `isCutBy`). pyArchInit's Extended Matrix connectors `<` and `>` have no direction I could verify, so unknown words are counted in `skipped_relation_words` and left out rather than guessed. A matrix with a silently reversed edge is worse than one with a reported gap.
- **Smaller surprises.** Opening the store read-write rewrote the file even for a read that was rolled back, so read-only paths now open it read-only. A CDN cached scripts longer than HTML, so returning visitors got a mix of two deploys until every asset was versioned by commit.

## What I learned

- **A Harris matrix really is a graph problem.** The questions excavators ask in words ("what does this seal?", "why is this later?") turn into one or two lines of Cypher once the relations are first-class, with their evidence on them.
- **Contradictions are data.** The most useful thing Strata produces isn't the clean matrix but the 268 places where the record disagrees with itself, each traced to the sheets responsible.
- **A transaction works as a validator.** Letting an agent propose, then checking against the would-be state and rolling back, is a simple and strong guardrail. The refusal, with its evidence, is often the most informative answer the agent gets.
- **One engine everywhere helps.** The same Cypher runs in the Python package, the CLI, the MCP server and the browser tab, so the viewer's "Cypher" links show the real query, not an approximation.

## What's next

- Phasing and comparing competing interpretations of the same site side by side.
- Reading more recording systems.
- Getting it in front of field teams during a season, when contradictions are cheap to fix because the trench is still open.

*Kenan Tepe data: Bradley Parker and Peter Cobb (eds.), Open Context, 2012, doi:10.6078/M7H41PBJ, CC BY 4.0. Code: Apache-2.0.*
