# Conclusions

**Maturity.** Stable discipline; the prose is reviewed by hand whenever a
default changes. Checked against `main` at 5449106 with its documents,
2026-10-14; its Electron study lines against the working tree at e19bb39,
2026-12-08; its documents table and its charts, 2026-12-22; its data-center
lines against the working tree of 2026-12-29.

**Role.** Each application's feasibility verdict and the public documents
around it, and the Electron study's verdict: static prose a person writes
against the promoted JSON (the Electron study's, against its scripts'
outputs: it has no model and no promoted JSON), never generated (ADR 001). A
conclusion answers its thesis (the research-wiki page) with the model's
all-in numbers (the Electron study's, with its tables).

**Serves.** Objective 5 (the public story) and objective 2 (every number
cites the promoted JSON, a claim ID or an investor-set dial).

**Edges.**
- In: the promoted JSON (the promotion page), the source ledger, the
  assumptions ledgers, and the investor's editorial direction.
- Out: the public story; the root `README.md` summarizes both applications
  for humans and must agree with these documents.

**The documents.** Marked * where they quote model numbers; the dial-change
checklists (the assumptions page) review each marked one, along with the
output-anchor sections of both assumptions ledgers.

| File | What it is |
|---|---|
| `data_center/conclusion.md` * | the data-center verdict: why build nodes and not just sell the launches, and the base case's headline numbers, with the feasibility (bear) case in its one hedge |
| `data_center/structural_case.md` * | the pitch: the engine, what the numbers refuse to count, the runway |
| `data_center/ai1_comparison.md` * | SpaceX's AI-1 design run through the same model |
| `communications/conclusion.md` * | the communications verdict: the engineering case and the product case side by side, never added |
| `communications/how_it_works.md` * | the engine behind the communications verdict: the spectrum, the satellite and its panel, the capacity chain, the devices, IoT's room, the orbit and its coverage floor, the fleet's costs and the engineering economics, and the product case's method, with their tables and charts |
| `communications/design.md` * | the family structure, the saturation curve and the run, the product case, the promotion flow, naming |
| `README.md` * | the public front page for both applications |
| `data_center/README.md` *, `communications/README.md` * | front pages and reading paths |
| `data_center/CURRENT_STATE.md` *, `communications/CURRENT_STATE.md` * | short handoffs |
| `electron/conclusion.md` | the Electron study's verdict: Electron's price a kilogram at 24 to 400 launches a year against SpaceX's rideshare, both orbits and both pricing settings side by side; unmarked, since it quotes its tables, not a model, and the stale check below reviews it |
| `electron/tables.md` | the tables that conclusion picks from, each row as its script prints it |
| `electron/README.md` | the Electron folder's front page: where to start and how to re-run the scripts |
| `neutron/conclusion.md` *, `neutron/tables.md` *, `neutron/README.md` * | the supporting Neutron Stage 2 scale and like-for-like Starship comparison study, separate from the two orbital applications, whose promoted numbers it quotes |
| `charts/` *, `data_center/charts/` *, `communications/charts/` *, `electron/charts/` | the documents' charts: standalone SVG files, static like the prose, each shown by a document beside it; the applications' plot promoted numbers, the Electron study's its tables |
| `rocket_lab_primer.md` | a one-page catch-up on Rocket Lab and its rockets, linked from the README; it quotes Neutron's published figures (the research page, Open) and names the communications application |

**Rules.**
- **Source Snapshot.** Each conclusion carries a Source Snapshot section
  naming the scenario and promoted JSON it was reviewed against (the
  Electron study's, the scripts' outputs).
- **Stale check.** A conclusion is stale until reviewed when its scenario,
  its promoted JSON, a claim ID or status it cites, or code that changes
  default semantics has changed; update it deliberately, or label it stale
  before publication. Data center:
  `git diff -- data_center/models/ data_center/conclusion.md`;
  communications: the same over `communications/models/iridium/default.json`,
  `communications/models/product_case/default.json`,
  `communications/conclusion.md`, `communications/how_it_works.md` and
  `communications/README.md`; the Electron study: the same over
  `electron/measurements/`, `electron/tables.md` and
  `electron/conclusion.md`. A chart goes stale with the document that shows
  it: nothing regenerates one, so a number that moves means redrawing it.
- **Every figure has a home.** On the data center's pages each dollar, ratio,
  percent and count is named in `data_center/page_figures.tsv`: a published
  number, a claim's row or another page. After a promotion
  `uv run python -m data_center.page_figures` writes them again, and a person
  reads the sentences around them. A figure no published file gives stands on
  its claim's row, which is typed by hand from the recorded run.
- **Source rules.** A model output cites its promoted JSON path and, in
  public prose, its claim ID. A scenario or source assumption cites its
  claim ID and the source ledger or research path. A derived
  interpretation (the same-margin token price, say) cites the JSON
  comparison path and its claim ID. Soft strategic rationale (cadence
  learning, infrastructure bootstrapping) stays qualitative unless a model
  value or a sourced claim supports a hard number. Public prose uses human
  labels and claim IDs; raw JSON paths belong in technical tables, query
  examples, code documentation and diagnostics.

**Public-document rules.** These add to the charter's Public documents
line (pending the investor's OK, as the charter's lines are):
- Structure: the answer, the plan by date, the engine, the unpriced upside
  named, the runway, then the one hedge.
- Never count again what a dial already prices: launch-cost gains are in the
  launch price, and scale and learning in the solar and radiator cost dials.
- Before bolder language ships, a fresh agent checks it adversarially.

**Guardrails for public claims.** Presentation follows the charter's
Quality bar; these add the claim boundaries:
- The data-center product is orbital AI inference, not frontier training.
- The default translates ground hardware into orbit, weighs a GPU package as
  built to fly (`RLDC-GPU-PACKAGE-MASS`), and makes two stated bets (a
  radiator run hot; solar, the radiator and the launch off a production line,
  the wings in price and in weight, `RLDC-SOLAR-RADIATOR-MASS`); it is not an
  engineered space-optimized design. Engineering upside
  (thermal path, derating, packaging, learning on the bus) is a future design
  argument, never a hidden input to the default.
- The ground comparison is a cost comparison, never proof or market
  validation. There is one count, building, launching, flying and the hours in
  shadow: a 2036 launch costs about what the ground pays, 1.01x
  (`RLDC-GROUND-ORBIT-RATIO-2036`). Say with it that every launch before 2036
  costs more, and sells for more. Never write that everything is counted: name
  what is not (insurance, financing, taxes, overhead, lost launches, GPU modules
  that fail in orbit, what the ground gets for its old ones).
- A node's panel feeds its GPU modules' average draw, 85 percent of their rating,
  to the last day (`RLDC-SOLAR-PANEL-SIZE`). Never write that they have full power.
- The feasibility (bear) case, 1.28x on July's own count
  (`RLDC-FEASIBILITY-CASE-1_28X`), stays visible, labeled so, and never leads.
- The data center's story answers first why Rocket Lab would build nodes and not
  just sell the launches. Say with it what the nodes cost up front, that their
  compute has to sell too, and the launch price at which selling wins, before
  any interest (`RLDC-LAUNCH-SALE-MARGIN`). A launch's cost is not its price:
  reuse has not lowered Falcon 9's list price, so the lower price of 2036 is an
  assumption.
- The flat point is what solar and the radiator cost, never what they weigh:
  their weight still sets how many GPU modules a launch carries.
- The data center has three price cases: bear (July 2026's own rule and count),
  base (1.5 times whichever costs more, the ground or the node) and up (1.7,
  `RLDC-PRICE-UP-CASE-1_7X`). Between base and up only the price moves. No price
  under 1.5 is shown for a launch: nobody sells one to keep less than a third. The
  one exception is the price at which the case fails, about 1.2 times what the
  ground pays (`RLDC-LAUNCH-SALE-MARGIN`).
- The same-margin token price, the solar and radiator cost sensitivity and the
  superseded thermal package-density sensitivity are separate claims.
- Launch cost and cadence are scenario assumptions, not Rocket Lab guidance.
- Lead the data-center headline with cadence and scale (that year's
  launches, new nodes and newly deployed megawatts); the living fleet's
  revenue run-rate goes in a separate sentence, said as the pace at the end of the
  year and never as the year's own sales.
- Tell the vertical-integration story in its strong form: Rocket Lab is its
  own customer for the bus, solar, radiator and thermal, integration,
  launch, operations and possibly communications; GPUs and some networking
  are the main outside purchases.
- Define any unit (a per-node power, say) against the current promoted JSON;
  never present the old large-capacity language as current. Write "SSO" or
  "sun-synchronous", never "synchronous orbit".
- Communications: keep the three lanes exact; subscribers are people and
  IoT are devices, never summed; frequency and bandwidth stay distinct;
  each people class's column is the whole fleet sold to that class alone,
  so the columns are never summed, and a business view weights them by
  shares of the fleet's beams the investor names, each margin re-derived,
  never averaged (ADR 006); the engineering and product cases stand side by
  side, never added (ADR 012), and IoT and government are never added (ADR
  011).
- Electron: demand is assumed, never forecast; both orbits side by side
  (SSO against Transporter, the 45-degree LEO against Bandwagon) and both
  pricing settings side by side (the margin held, the price held), never
  added; no application flies on Electron. Its conclusion keeps the
  structure above except the plan by date, since it reads each launch rate
  after ten years at that rate, in no calendar year.

**Terms.** feasibility study, margin, device class, the three lanes,
investor-set (see `CONTEXT.md`).

**State.** Both applications have a conclusion. The data center's names its
three promoted files in its Source Snapshot and has the structural case and
the AI-1 comparison beside it; the communications one names its own three, the
engineering case (`iridium-v7`) and the product case (`product-case-v1`) side
by side. The Electron study's names its scripts' outputs there; the Neutron
study's, its tables and the promoted files it quotes, and says that its script
and research are not in this repository.

**Open.** Nothing on this page.

**Tests.** The em-dash guard covers every `*.md` in `data_center/`,
`communications/` and `docs/`, every file in `electron/`, and the root
documents; `code/tests/test_electron_measurements.py` checks that the
Electron tables page's table lines are its script's rows, in its order, and
that every launch-rate row of the Electron conclusion's tables and of the
README's Electron section is one of them;
`code/tests/data_center/test_cli_promote.py` checks that promotion leaves
`data_center/conclusion.md` untouched, and
`code/tests/data_center/test_pages.py` that every figure on the data center's
pages is what its home says. Missed: no test checks the numbers on the other
applications' pages, the links or claim IDs the prose cites, a number written
in words or in a unit the page tool does not read, or the numbers a chart
plots, and the em-dash guard reads the charts in `electron/` alone.

**If this changes, update here.** A document or a folder of charts added or
retired; a rule; a guardrail.

**Drill down.** The documents above;
`docs/adr/001-static-conclusion-dynamic-models.md`;
`research/SOURCE_INDEX.md` for a claim's status.
