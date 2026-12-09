# Thesis: Electron taken to its limits

> Captured 2026-12-08. This is the investor's raw, unfiltered gut: the
> hypothesis as first stated. It is deliberately crude and may contain wrong
> thinking. Nothing here is validated; the point is to write the mental model
> down so each piece can be tested. Never overwrite; append. "Revision N"
> follows a synthesis; "Revision Na, lint corrections" follows a lint pass that
> corrected numbers without changing the belief.

## The hypothesis

With demand assumed, Electron pushed to about 100 and then 200 to 400 launches
a year gets cheap enough, through amortization and Wright's law down to a floor
near the cost of materials, that its price per kilogram comes "basically to
where Falcon is right now on rideshare". A market for Electron also lasts
decades: as long as a payload fits and the price is good, Electron reaches
custom orbits with proven reliability, while the big rockets fly their owners'
constellations.

## How the investor imagines it working

In his words (2026-12-08; in full in the brainstorm's section 2,
`.agent/lifecycle/brainstorming_electron_scale_12_08.md` (local)):

- **The frame.** "The basic idea is to draw a conclusion about what happens if
  we take Electron to the limits. Let's assume there's a market. That's just an
  assumption." Later: "What we are doing is assuming the demand is there."
- **The first force, amortization** (his word, confirmed: "Amortization.
  That's the word. Amortization."). "Basically, even if they had a couple more
  launch sites, you're launching so much that the cost gets divided and becomes
  negligible." "If you do another pad, it's insignificant."
- **The second force, Wright's law.** "The second point is scale, which is
  Wright's law. Your cost drops with manufacturing. What I'm getting at is that
  these rockets are coming off an assembly line. We don't know what that
  Wright's law number is."
- **The floor.** "At some point, you get close to the cost of materials and it
  becomes diminishing returns."
- **The headline.** "even at 100 flights, you get the price down. Even 200 to
  400 flights a year for Electron gets you basically to where Falcon is right
  now on rideshare."
- **The market.** "every launch provider was one constellation away from being
  the launch customer. Every provider at some point is going to switch to you.
  Right now, even SpaceX uses all of its launch capacity itself. Rocket Lab, at
  some point, is at least going to be using 50% of it." And "as long as the
  payload can fit on Electron and the price is good, there will still be an
  Electron market decades out. It also gets you to custom orbits. It will
  probably be more expensive, but it will be accessible, and reliability will
  be proven."
- **Reusability is not the point here.** "everybody gets focused on
  reusability, which is good. But at this scale, they miss something":
  amortization.
- **The pads.** "imagine a new pad at the best location. That just gets
  factored in." "We will put the pads where they need to be." "we can assume
  that they build another pad for this. I think they're building one in Alaska
  anyway."
- **The model he wants after this.** "I don't want models that are too
  complex. They are usually not good. You just bake the assumption in." Two
  dials: "When Rocket Lab gets to these numbers, does it keep its margin and
  lower the price, or does it increase its margin?"
- **His earlier analysis** (with another agent; unverified, kept at
  `.agent/other/electron_scale_12_08/sources/electron_scaling_economics_download_12_08.md` (local)):
  Electron's cost per launch falls from $4.9M (2026) to about $2.5M to $2.7M at
  100 a year and $1.0M to $1.5M at 200 to 400 a year; with the margin held, the
  price falls to about $1.6M to $2.7M, about $8,300 a kilogram to LEO at the
  top tier's high end against $6,500 for Falcon's Transporter rideshare. "I
  think these conclusions are about right, but we have to verify all of this."

## Who it is for, and why it would matter

The investor analyzing Rocket Lab (RKLB), and any reader checking the reasoning
(the charter, `AGENTS.md`). Electron is usually seen as a small, capped
business squeezed by rideshare, Neutron and Starship. If its cost falls this far
with volume, Electron is a lasting, low-cost dedicated launcher with pricing
power, a business no one prices in public.

## Load-bearing assumptions

The claims that, if false, sink the hypothesis. Each is a research target.

1. **A1, learning.** Electron's variable cost falls by a meaningful share each
   time the number of rockets built doubles, and keeps falling out to a few
   thousand rockets. *Falsified if* Electron's own cost history and the
   analogues of rockets, engines and mass-made aerospace hardware show learning
   far below 10% a doubling, or a flattening near today's volume.
2. **A2, the floor.** The floor (materials, testing, the reliability every
   orbital rocket must carry) sits near $1M to $1.5M a launch or lower.
   *Falsified if* the bill of materials and testing put it well above about
   $2.5M, where no cadence brings the price near rideshare.
3. **A3, amortization.** The fixed pool (pads, range, crews, factory) is a
   small share of each launch at 100 to 400 a year, even with added pads.
   *Falsified if* most of today's "fixed" cost scales with launches (crews per
   launch, range fees per launch), so it does not amortize.
4. **A4, payload from the best pad.** A pad at the best location keeps
   Electron's SSO payload near or above today's 200 kg. *Falsified if* the
   payload to the SSO orbits customers buy is far below 200 kg; the share the
   orbit itself takes, which no pad removes, sets how much a pad can do.
5. **A5, the comparison.** Falcon's rideshare costs about $6,500 a kilogram
   today, and Electron at 200 to 400 a year comes near it to the same orbit.
   *Falsified if* rideshare is far cheaper than that, or Electron stays more
   than about twice it per kilogram at every cadence.
6. **A6, a lasting market.** The big rockets' capacity goes mostly to their
   owners' constellations, and payloads that need their own orbit and schedule
   keep paying for a dedicated ride. *Falsified if* rideshare plus a space tug
   serves custom orbits for much less, with capacity to spare, or Starship
   rideshare undercuts both.
7. **A7, the cadence can be built.** Rocket Lab can build and fly 200 to 400
   Electrons a year (engines, batteries, composites, pads, range, licences).
   *Falsified if* a hard limit (a supply chain, or a range or licence cap that
   new pads cannot lift) holds Electron far below 200 a year.

## What we are evaluating

What Electron's cost, price and price per kilogram come to at about 100 and 200
to 400 launches a year; how they compare with Falcon rideshare to the same
orbit; and whether a market for dedicated Electron launches lasts.

- **Yes:** verified numbers put the cost per launch in the earlier analysis's
  ballpark at 200 to 400 a year, and the price per kilogram within reach of
  rideshare to the same orbit, with evidence that the market lasts.
- **No:** the floor or the learning rate holds the cost far above that;
  rideshare plus a tug serves custom orbits for much less; or a hard limit caps
  the cadence.
- **The best-case path:** the cadence, the pads and the price setting at which
  it works, and what it hinges on.

## What this research leaves to other steps

None of these is deferred; each belongs to another step:

- The model: a small Electron model, after this research and the brainstorm's
  input document, on the investor's go.
- A demand forecast: demand is assumed (his word); the research gathers
  evidence only.
- Refueling, HASTE and other uses as businesses of their own: evidence of a
  lasting market only.
- Starship as a modeled vehicle: the charter models only what Rocket Lab flies;
  Starship enters as a competitor.

---

## Revision 1, 2026-12-08 12:50 (after wave 1 and its synthesis)

**The headline shift: the cost leg holds within the investor's order of
magnitude, the price-per-kilogram leg does not, and the market leg
strengthens.** (`research/rocket_lab/electron/scale/synthesis/wave_1_synthesis.md`, § 1; the arithmetic in
`research/rocket_lab/electron/scale/measurements/tier_arithmetic_w1_12_08.txt`, M6.)

- **The two forces stand, restated.** Amortization is Rocket Lab's own lever
  ("fixed cost absorption"), and learning of 5 to 20% a doubling is plausible.
  Electron's record cannot yet separate them (M4: 19 to 25% at a $14M to $24M
  fixed pool, about 10% at $30M), and its cost held flat at $4.9M through 9M
  2026 (`research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md`).
- **The cost belief, revised** from about $2.5M at 100 a year and $1M to $1.5M
  at 200 to 400 a year, to about $2.4M to $3.4M (central $3.1M to $3.3M) and
  $1.8M to $3.2M (central $2.3M to $3.0M) after 5 to 10 years at each rate. The
  earlier analysis's figures are the optimistic end: every input at its best
  reaches $1.46M at 400 a year after 10 years.
- **The comparison, restated.** "Where Falcon is right now on rideshare" is
  $7,000/kg to SSO in 2026 (not $6,500), $7,500 reported for 2027, and reported
  closed for dates past late 2028; at the modeled cadences no benchmark is
  published (`research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md`).
- **The comparison's basis: per kilogram to the same orbit.** 200 kg to a 500
  km SSO against Transporter; the 300 kg is a maximum to a low orbit, and a
  working 500 km LEO takes about 270 to 282 kg, with no LEO rideshare price
  published (`research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md`).
- **The price belief, revised.** With today's 43.7% margin held, Electron at
  scale is about 3 to 4 times rideshare per kilogram to SSO in the central case
  (about 2 times at the best corner). Parity needs a $1.4M price: never at
  today's margin, and at zero margin only at the best corner after about 11.5
  years at 400 a year. "Basically where Falcon is" does not hold per kilogram.
- **The investor's second dial leads.** With the price held at $8.7M, scale
  turns into margin: the measures' margin rises from 43.7% to about 61 to 80%.
- **A3:** amortization works, and another pad is small, as the investor said
  ("If you do another pad, it's insignificant"); but the pool is semi-variable,
  growing to about $60M to $150M a year at 200 to 400 a year: $0.15M to $0.75M
  a launch, small against today's $4.9M, not negligible against a $1M to $1.5M
  target.
- **A4:** about 200 kg to a 500 km SSO from any pad; new pads buy cadence,
  schedule and orbits, not payload.
- **A7:** licences, not pads, bind: about 141 a year licensed today; 200 to 400
  a year needs 4 to 8 pads at more licensed sites and a factory past its 52 a
  year. The investor's Alaska pad is real: LC-4 at Kodiak, being built.
- **A6:** strengthened by rideshare's rising price and reported closing, and by
  the big rockets' captive capacity (Starlink 74.5% of Falcon 9's 2025
  launches); the open threat is Starship rideshare after 2028.
- **New, the full-cost margin.** The measures' 43.7% leaves out R&D and SG&A;
  on the one reading found, today's full-cost margin may be near zero, rising
  steeply with cadence. Electron's share of operating costs is the investor's
  to set.
- **New, demand's scale.** 400 a year is $1.7B to $3.5B a year of Electron
  revenue against a 2025 market sized at $0.37B to $1.8B (demand assumed, not
  forecast).

## Sharpened thesis statement (Revision 1)

> At 200 to 400 launches a year Electron's cost per launch roughly halves, to a
> central $2.3M to $3.0M ($1.8M to $3.2M on Electron's own record), within the
> investor's order of magnitude, through amortization and learning that the
> record shows but cannot yet separate. Per kilogram to the same orbit it does
> not reach Falcon's rideshare: about 3 times $7,000/kg at today's margin, with
> parity needing a $1.4M price that no reading reaches at today's margin. Scale
> shows up as margin instead: at today's $8.7M price the margin rises from
> 43.7% to about 61 to 80%. The market leg strengthens as rideshare rises in
> price and reportedly closes after 2028, and the big rockets fly their owners'
> constellations; Starship rideshare is the open threat. No hard wall: the path
> leans toward pricing power at a halving cost, not per-kilogram parity. Open:
> Electron's fixed share and learning, the floor, the post-2028 benchmark, and
> licences past 141 a year.

## Revision 1a, 2026-12-08 13:59 (lint 1 corrections)

Numbers corrected; the belief is unchanged (lint 1's report;
what changed where, its applied record; both kept locally in `.agent/other/feasibility_electron_scale/` (local)).

- **The two forces (M4).** Electron's record reads 15 to 25% a doubling at a
  $14M to $24M fixed pool, 10 to 14% at $30M and about none at $40M (M4, with
  and without 9M 2026); the grid's least-squares best is $30M on the full years
  and the $40M edge, with no learning, once 9M 2026 is in. Revision 1 paired
  the full years' 19 to 25% with the nine months' 10%.
- **A7, the licences.** At most about 132 launches a year are licensed at
  Electron's sites today (LC-1 120, LC-2 12) and about 141 once LC-4 flies
  (Kodiak's 9) [DERIVED]; Wallops' and Kodiak's allowances are site-wide and
  shared, and Wallops allowed only 6 liquid-fuelled launches a year as of 2024,
  which may hold LC-2 below 12 (open). Revision 1 had about 141 today.
- **A3's at-scale pool.** The pool's $60M to $150M a year at 200 to 400 a year
  is an estimate [ESTIMATE, document 03 § 3.6]; the cost and price ranges above
  rest on it, on the floor (an estimate) and on settings the investor sets (S1
  § 5).
- **The comparison's basis.** The 300 kg is likely a maximum to a low orbit
  [ESTIMATE, from the user's guide's chart caption]; a working 500 km LEO takes
  about 270 to 282 kg.
- **The sharpened statement's price clause.** Per kilogram to the same orbit
  Electron stays about 3 to 4 times $7,000/kg at today's margin (central, 2.9
  to 3.8 at 200 to 400 a year), not about 3 times.

## Revision 2, 2026-12-08 15:48 (after wave 2 and its synthesis)

From the wave 2 synthesis (`research/rocket_lab/electron/scale/synthesis/wave_2_synthesis.md`, S2, its § 8
proposal; the arithmetic is M13), with the investor's shape for the work
(2026-12-08 13:16). The belief moves on cost, price and margin; the market
leg holds on narrower evidence; the research is ready for his inputs.

- **Read the record in the projection's dollars.** The projections are in
  2026 dollars, so Electron's learning is read from its record deflated to
  2026 dollars (S2 § 9 (a)): about 15% a doubling on a $39M pool, where the
  record's two fits meet and the analogues' 2026-dollar bracket has its
  middle, against the nominal record's 10% on $30M (M13 § 2).
- **Revise the cost belief** from Revision 1's central $3.1M to $3.3M at 100 a
  year and $2.3M to $3.0M at 200 to 400 a year to $2.45M to $2.74M and $1.75M
  to $2.37M after 5 to 10 years (the analogue pairs: $2.19M to $2.93M and
  $1.75M to $2.60M) (M13 § 4, § 12). At 100 a year this is the earlier
  analysis's $2.5M to $2.7M; at 200 to 400 a year it stays above its $1.0M to
  $1.5M, reached only on the best-case route ($1.23M; M13 § 8).
- **The floor leads at 400 a year.** On the deflated record Wright's law
  reaches $1.37M at 4,100 built, under the $1.5M reference, so the floor, an
  estimate, sets the cost there: $1.62M to $2.55M across $1.0M to $2.3M (M13
  § 5).
- **Revise the price belief.** At today's margin, Electron at scale is 2.22
  times 2026 rideshare per kilogram to SSO at 400 a year after 10 years (2.07
  times 2027's), 2.67 times at 200 and 3.11 at 100 (M13 § 6.1): about twice at
  400 a year late in the window, never parity (1.46 times at the limit). Against
  the dedicated small launchers flying it sits inside their range (M13 § 6.2).
- **The margin is now the full-cost margin.** The CFO's nut is a gross-margin
  remark, replaced by document 05's allocation rules (S2 § 9 (b)): today -21.4% to
  +19.1%, 7.7% on the middle rule; with the price held, 63.2% at 100 a year and
  77.7% at 400 after 10 years on the middle rule, 43.6% and 53.3% if SG&A grows
  with revenue; with the margin held, 26.5% and 37.6% (M13 § 9). Amortizing
  operating costs does more than amortizing the pool.
- **A3:** the pool grows with sites and lines; document 08 prices a site at $3M
  to $10M a year and a line's capital, while a line's overhead is unpriced
  (M13 § 11). Today's pool is $32M to $45M on the analogue pairs (M11's method
  keeps $7.5M to $67.5M within its interval; M13 § 2.3); the quarters bound
  the part booked by the quarter at about $24M
  (`research/rocket_lab/electron/scale/economics/05_electron_full_cost_and_record.md`, § 5).
- **A7:** licences bind at 128 a year today, 137 once LC-4 flies and 164 with
  Kodiak's 36 (not 132, 141 and 168); the factory built 22.7 a year in 9M 2026
  on a line built for 52; New Zealand's debris total and Mahia's lease are two
  window-scoped limits inside the 10-year window at full cadence (M13 § 10).
- **A6:** holds, no longer strengthens on the freeze: the freeze is reported,
  not confirmed by SpaceX; the leg rests on contracts past 2028 and on the
  buyers' own reasons; dedicated buyers pay about 12 times a 2026 rideshare
  per 100 kg satellite, not "at least about 6"; demand is concentrated in two
  radar operators; HASTE, sold whole, is about a quarter of 2027's launches
  (`research/rocket_lab/electron/scale/market/09_dedicated_market_after_2028.md`, Summary).
- **The shape of what follows, the investor's (2026-12-08):** "I want some
  research to define off of. I want a brainstorming document, which is
  basically the inputs. Then all we are going to do is decide if we need a
  model off that and write a conclusion." So the research ends here; his
  inputs document comes next (S2 § 7 gives its ranges); a model is a decision
  after the inputs, not a given; and one conclusion comes last.

## Sharpened thesis statement (Revision 2)

> Read in the dollars it is projected in, Electron's own record puts a full
> rocket at about $2.45M to $2.74M a launch at 100 a year, the earlier
> analysis's figure, and about $1.75M to $2.37M at 200 to 400 a year after 5 to
> 10 years, within the investor's order of magnitude, through amortization (of
> the fixed pool and, larger, of operating costs) and learning near 15% a
> doubling that the record cannot separate; at 400 a year the floor, unmeasured
> beyond materials, sets the cost. Per kilogram to the same orbit at today's
> margin Electron comes to about twice rideshare at 400 a year late in the
> window (2.2 times 2026's price; 2.7 and 3.1 times at 200 and 100 a year),
> never to parity, and inside the dedicated small launchers' range. Scale shows
> up as a full-cost margin: from about 8% today on the middle rule to about 63%
> at 100 a year and 78% at 400 with the price held, 44% and 53% if SG&A grows
> with revenue. The market holds for buyers who need their own plane and
> schedule, with contracts past 2028, and for HASTE, which no rideshare can
> fly; it is concentrated in two radar operators, and the rideshare freeze past
> 2028 is reported, not confirmed. No hard wall: licences, New Zealand's debris
> total and Mahia's lease bind inside the window, each lifted by the investor's
> pads setting. The path leans toward pricing power at a falling cost. Next:
> his inputs, then a decision on a model, then one conclusion.

## Revision 2a, 2026-12-08 18:11 (validation corrections)

From the validation before the move into the repository (the validation's report;
what changed where: its applied record; both kept locally in `.agent/other/feasibility_electron_scale/` (local)). The numbers move; the belief does not.

- **The middle rule's R&D anchor in 2026 dollars.** R3's pre-Neutron R&D, Rocket Lab's FY2020
  $19.1M, is in 2020 dollars inside margins stated in 2026 dollars; carried by CPI-U (333.2 over
  258.8) it is $24.6M, so R3 charges $80.5M a year, not $75.0M (M13 § 9). The full-cost margin on
  the middle rule is 5.1% today, not 7.7%; with the price held after 10 years, 62.5% at 100 a
  year, 71.2% at 200 and 77.6% at 400, not 63.2%, 71.5% and 77.7%; 43.0% and 53.2% if SG&A grows
  with revenue, not 43.6% and 53.3%; with the margin held, 25.2% and 37.2%, not 26.5% and 37.6%.
  On the anchor in 2020 dollars, document 05's tables' basis, the old figures stand, stated once in
  M13 § 9.
- **The LEO at Bandwagon's 45 degrees.** Set against Bandwagon, which flies to 45 degrees, a 500
  km LEO takes 265 to 276 kg (M8's method, the plane by M3's vector formula; M13 § 1), not the
  due-east 270 to 282 kg: at 400 a year after 10 years, $11,251 to $11,739/kg at today's margin,
  1.61 to 1.68 times $7,000, not $11,000 to $11,507 and 1.57 to 1.64 (M13 § 6.1;
  `electron/tables.md`, tables 3 and 4).
- **The 100-a-year pool, stated.** The 100-a-year row runs on $58.8M, M13's interpolation between
  today's $39M (up to 52 a year) and $100M at 200 a year; on the whole $100M it costs $2.87M a
  launch and sells at $5.09M, $25,448/kg to SSO (3.64 times 2026 rideshare), with the price held
  67.1% on launch cost and 57.8% on the middle rule (M13 § 3).

The sharpened statement (Revision 2) stands with one clause moved: scale shows up as a full-cost
margin from about 5% today on the middle rule to about 63% at 100 a year and 78% at 400 with the
price held, 43% and 53% if SG&A grows with revenue.
