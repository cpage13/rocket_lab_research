# Communications

Iridium owns a rare, globally coordinated slice of L-band spectrum that holds through rain and clouds and tolerates foliage, currently served by 66 satellites. Rocket Lab acquired Iridium on 2026-12-17, and this folder models what happens if Neutron rebuilds that network on Iridium's owned 8 MHz and what that network would sell.

- **$10,102.8M a year at an 84.6 percent margin** in FY2036 in the product case's typical market, at the investor's prices held flat (on 4,288 satellites flying at $1,554.4M a year), about four fifths from IoT.
- In FY2036 the fleet would serve **19.7 million people ($2,366.8M a year, 34.3 percent own margin)** on the small terminal alone, or **2.7 million people ($1,647.1M, 5.6 percent own margin)** on the mounted terminal alone, in the engineering case.
- **The modeled numbers leave out:** relay for other satellites (satellite to satellite, network to network), assured positioning, navigation and timing beside GPS (PNT), government contracts, IoT over the open ocean and empty land, phones and voice (held for their own later model), and Rocket Lab's own plan for more than 1,000 beams a satellite (COMM-729). All of it is upside these numbers do not price ([the upside not priced](conclusion.md#the-upside-not-priced)).
- **Read them side by side, never added:** Start with the visual story in **[conclusion.md](conclusion.md)**, then drill into the physics and math in **[how_it_works.md](how_it_works.md)**.

### Quick Links

- **The verdict and story:** [conclusion.md](conclusion.md)
- **How the network and models work:** [how_it_works.md](how_it_works.md)
- **The promoted numbers and sources:** [Iridium artifact](models/iridium/default.json), [product-case artifact](models/product_case/default.json), and the `COMM-*` source ledger in [../research/README.md](../research/README.md)
- **The assumptions and architecture:** [assumptions.md](assumptions.md) and [design.md](design.md)
- **The model code:** [communications package](../code/src/communications/) and [product-case package](../code/src/product_case/)
- **Running and promoting the models:** [commands below](#running-the-models)

## How The Pieces Fit Together

Two active models run in sequence: the Iridium model on its scenario and the saturation curve, then the product case on the Iridium artifact and its own scenario. A person reviews both promoted files into the prose you read here:

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#dbeafe", "primaryBorderColor": "#1f6feb", "primaryTextColor": "#0f172a", "lineColor": "#475569"}}}%%
flowchart LR
    SCEN["iridium.yaml + saturation_curve.json"] --> IR["Iridium Artifact (Engineering Case)"]
    IR --> PC["Product-Case Artifact (2,000 Drawn Markets)"]
    PCS["product_case.yaml"] --> PC
    IR -->|reviewed by hand| DOCS["conclusion.md + how_it_works.md"]
    PC -->|reviewed by hand| DOCS
```

## The Three Lanes

Satellite communications runs in three separate lanes, kept strictly apart here because the device, spectrum, and competition differ in each:

| Lane | Hardware and spectrum | Status in this folder |
|---|---|---|
| **Cellular** | Phones on cellular spectrum (phone already has the radio, spectrum must be leased or bought) | Documented and on hold (High-Bandwidth Cellular Pure Play model) |
| **Broadband** | Dish on Ku or Ka spectrum (abundant spectrum and terminal-gain physics, Starlink's home market) | Deliberately out of scope (research scope choice, not a model verdict) |
| **MSS** | Purpose-built or in-chipset devices on Iridium's owned, global, thin L-band | Active focus (the Iridium model and the product case) |

More lanes may follow. The broadband dish lane stays out of scope because abundant spectrum and established terminal physics make it a well-trodden problem, keeping this work focused on the thin-spectrum MSS constraint. People and IoT devices are always counted separately and never added.

## The Models

Two published models size the Iridium rebuild side by side, while a third cellular model waits on hold.

**The Iridium model** (the engineering case) finds the most Iridium's owned 8 MHz of L-band can carry on a Neutron-launched next-generation fleet at full launch cadence. It has its own scenario, module, and two promoted artifacts under [models/iridium/](models/iridium/): the saturation curve and the model's artifact.

It sells every seat of each people class (the small terminal, the mounted terminal, and a phone class waiting on a phone chip for the band) and publishes IoT's room and each IoT class's capacity beside them, never a count sold. The full 10.5 MHz span (COMM-611) was refused by the FCC on 2026-04-23 (DA 26-398), with no review of that part found as of 2026-11-16, so it appears as a linear note in the conclusion rather than a run. Rocket Lab's acquisition of Iridium (closed 2026-12-17) makes this the incumbent-modernization question.

**The product case** stands beside it, with its own scenario and artifact built on the Iridium artifact (and never feeding back into it). It models what that network would sell at the investor's prices held flat across four classes (the small terminal, the mounted terminal, minimal-packet IoT, and data IoT) over 2,000 drawn markets, reporting the typical market as its headline. The two cases stand side by side and never add.

**The High-Bandwidth Cellular Pure Play model** is kept, documented, and on hold. It compares phones on cellular spectrum per subscriber against ground cellular (the greenfield direct-to-cell question), sharing fleet, cost, and cadence machinery with the Iridium model, with no scenario file or artifact of its own.

## Reading Path

Start with the conclusion for the story, then drill into the technical companion, assumptions, promoted JSON, code, or source ledger:

| Path | What it is |
|---|---|
| [conclusion.md](conclusion.md) | The verdict, charts, and headline numbers, both cases side by side. Start here. |
| [how_it_works.md](how_it_works.md) | The full technical and modeling breakdown behind the conclusion. |
| [assumptions.md](assumptions.md) | The default-assumption ledger and source-status taxonomy. |
| [design.md](design.md) | The application's architecture: models, folders, saturation curve, readings, and promotion. |
| [models/iridium/default.json](models/iridium/default.json) | The Iridium model's artifact (the engineering case), schema `iridium-v7`, with its stated assumptions. |
| [models/iridium/saturation_curve.json](models/iridium/saturation_curve.json) | The saturation curve the Iridium model reads, schema `saturation-v2`. |
| [models/product_case/default.json](models/product_case/default.json) | The product case's artifact, schema `product-case-v1`. |
| [CURRENT_STATE.md](CURRENT_STATE.md) | Short handoff. |
| [../code/scenarios/iridium.yaml](../code/scenarios/iridium.yaml) | The Iridium scenario. |
| [../code/scenarios/product_case.yaml](../code/scenarios/product_case.yaml) | The product case's scenario. |
| [../code/src/communications/](../code/src/communications/) | The Iridium model, the saturation module, and the shared engine. |
| [../code/src/product_case/](../code/src/product_case/) | The product case. |
| [../research/README.md](../research/README.md) | The evidence wiki and the `COMM-*` source ledger. |

## Running The Models

Run the Iridium model directly in Python from `code/`, or promote both JSON artifacts in order whenever a scenario changes.

Run the Iridium model from `code/`:

```sh
uv run python -c "
from pathlib import Path
from communications.config import load_comms_config
from communications.iridium import run_iridium_model
from communications.saturation_curve import load_saturation_curve
config = load_comms_config('scenarios/iridium.yaml')
curve = load_saturation_curve(Path('..') / config.iridium.saturation.curve_path)
print(run_iridium_model(config, curve).iridium.years[-1])
"
```

Promote the artifacts, in order, from `code/` (a relative output path anchors to the repository root):

```sh
uv run python -m communications.json_output scenarios/iridium.yaml \
    communications/models/iridium/default.json
uv run python -m product_case.json_output scenarios/product_case.yaml \
    communications/models/product_case/default.json
```

Because the product case reads the Iridium artifact, promote it again whenever that artifact changes. The saturation curve has its own command: `uv run python -m communications.saturation scenarios/iridium.yaml communications/models/iridium/saturation_curve.json`. Run it only when one of the curve's inputs changes: its last measured run took about 52 minutes and an 11.2 GB memory bound, so it is never run casually. Promotion does not rewrite [conclusion.md](conclusion.md): after a scenario change, review the JSON and update the conclusion deliberately.

## Four Rules Behind Every Number

Device-first hardware, standalone class columns, an explicit phone-chipset caveat, and full source traceability govern every number in this folder.

- **Device-first hardware:** The service is device-diverse, with phones as a later path rather than the focus. The small terminal and the mounted terminal are purpose-built, and IoT modules need no chipmaker's permission.
- **Standalone columns:** Every class runs side by side in one run. Each class's column is the whole fleet sold to that class alone, never summed.
- **Phone-chipset caveat:** No standard phone chipset carries Iridium's band today. The band is now a 3GPP standard band, and Iridium activated its NTN Direct narrowband IoT service on it on 2026-11-17. The model states this ecosystem assumption in every output rather than assuming it silently.
- **IoT focus and traceability:** IoT is the network's focus: the engineering case publishes its room and capacity, while the product case publishes its devices and revenue. Each number carries its basis (investor-set, certified, a sourced or derived estimate, or a scenario value), traceable through the [assumptions ledger](assumptions.md) to the research wiki.

For the sibling data-center application, see [../data_center/README.md](../data_center/README.md).
