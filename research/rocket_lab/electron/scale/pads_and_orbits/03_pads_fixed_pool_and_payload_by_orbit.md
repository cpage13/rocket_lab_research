# Topic 03: Electron's pads, the fixed pool, and payload by orbit

Wave 1, document 03. Written 2026-12-08; status: reviewed (linted twice; the sources behind the tables re-checked before the move (2026-12-08)). Every status below
is as of 2026-12-08 unless it carries its own date.

Corrected 2026-12-08, lint 1 fix 8: the Q3 call dated 2026-11-09; the swing and insertion gap told apart; pads at 50 to 60 a pad; the nut's scope and its HASTE-cost sensitivity added.

Corrected 2026-12-08, lint 2 fix d2: LC-2 licensed for 8 (the FY2025 10-K) and the licensed ceiling at most 137 a year (128 today, 164 with Kodiak's 36); the LC-1 instrument; the same-pad interval flown, 6 d 21 h 17 min; the nut read as a gross-margin remark (05 § 1.2); "consents permit" wording.


Tags: [FACT] two or more independent sources; [FACT-SS] one source;
[DERIVED] arithmetic shown; [ESTIMATE] a judgment, its basis stated;
[UNKNOWN] not found, never filled in. Source kinds: **RL** is Rocket Lab's own
word (a release, its payload user's guide, an earnings call); **REG** a
regulator or site operator (a council, the Alaska spaceport, NASA); **PRESS**
a news report; **WIKI** Wikipedia. Quotations from the web are paraphrased;
the numbers are carried only from page text a fetch returned.

## Summary

**Red flag check: none found.** No licence or range cap turned up that new
pads cannot lift. One caution for A7 (the cadence can be built): today the
binding limits are each site's licensed allowance, not pad hardware. LC-1 is
licensed for up to 120 launches a year, LC-2 for 8 (the FY2025 10-K; 9 in the FY2024 10-K; 12 was the 2018 plan) (Wallops allows 18
launches a year site-wide, only 6 of them liquid-fuelled, as of 2024), and
Kodiak's spaceport for 9 a year (36 requested, not approved). That is
at most 137 a year across Electron's sites once LC-4 flies [DERIVED: 120 + 8 + 9], 128 today,
and the Wallops and Kodiak allowances are shared with other users. Reaching
200 to 400 a year needs LC-1's allowance raised or more licensed sites, each
its own licensing and environmental process; a pad alone does not raise a
site's allowance.

1. **Electron's pads today.** Three pads: LC-1A at Mahia (ground broken
   December 2015, opened September 2016, first launch May 2017), LC-1B beside
   it (begun 2019, first launch February 2022) and LC-2 at Wallops (built
   February to December 2019 for about $20M with Virginia Space, first launch
   January 2023). LC-1 has flown 88 launches (46 from Pad A, 42 from Pad B) as
   of 2026-11-27; Electron's total is 101 (9 of them HASTE), so LC-2 has flown
   about 13. **Yes, LC-1 is licensed for up to 120 launches a year** (once
   every 72 hours); LC-2 is licensed for 8 (FY2025 10-K). The fastest turnaround flown from
   one site is 37 h 40 min (two LC-1 launches, June 2025), and two missions
   from the two sites within 24 hours (November 2024); the shortest same-pad
   interval flown is 6 d 21 h 17 min (about 53 a year; 08 § 2.2). LC-1 reaches 39 to 120 degrees directly (Rocket Lab also states
   sun-synchronous down to 30 degrees, which below 39 needs steering); LC-2
   reaches 38 to 60 degrees. Confidence: high on dates, licence and
   inclinations; medium on the counts per pad (one source).
2. **New pads: the investor's recall is right.** Rocket Lab is building
   Launch Complex 4 at the Pacific Spaceport Complex in Kodiak, Alaska: two
   pads side by side, the first under construction and due in January 2027,
   the second planned; it is the first site of GHOST, Rocket Lab's
   containerized launch system (announced 2026-08-10), and its first flight,
   suborbital HASTE, is due in 2027 under a $266M Space Force contract (12
   suborbital launches plus 6 options through 2028). Orbital Electron from
   Kodiak is described as possible, not announced. No other new Electron pad
   was found. Confidence: high that the pads are being built; medium on dates
   and on orbital use.
3. **What a pad costs and carries.** Rocket Lab's own full site cost about
   $20M (LC-2, planned 2018); an added pad at an existing complex costs much
   less (LC-1B shares Pad A's hangar, road and range control on a pad smaller
   than a tennis court; its cost is not disclosed). State-built analogues run
   about $22M (Kodiak's upgrades, federal) to about NOK 650M, some EUR 60M
   (Andøya's proposed second pad). One pad carries about 60 launches a year at
   LC-1's licence [DERIVED: 120 over two pads]; Rocket Lab says its three pads
   are no constraint up to its factory's 52 a year. At 50 to 60 a pad (§ 2.5), 200 to 400 a year
   needs about 4 to 8 pads [DERIVED]. Confidence: medium.
4. **The fixed pool is tens of millions of dollars a year, and it grows with
   sites.** A line through Launch Services' cost of revenue (FY2020 to FY2025)
   gives about $14M to $24M a year that does not move with launches, plus about
   $4.4M to $4.9M a launch [DERIVED]; the CFO's remark that 24 HASTE launches a
   year would cover the Electron business's fixed costs reads as roughly $110M a
   year, operating costs included [ESTIMATE], a wider scope than the pool inside cost of revenue: $110M / 24 = $4.58M a launch cannot sit inside the $4.9M measure (S1 § 8 (b)). Wave 2 (`research/rocket_lab/electron/scale/economics/05_electron_full_cost_and_record.md`, § 1.2) reads the remark in full context as a gross-margin statement (24 HASTE launches a year for target gross margins), not a size for the business's fixed costs; operating costs come from an allocation rule (05 § 1.3). The earlier analysis's
   illustrative $40M a year is the right order of magnitude. But the pool is
   semi-variable: each new site adds
   standing crews (LC-2 was planned with 30 staff, up to 100 for a launch
   campaign) and the factory steps up past 52 a year, so at 200 to 400 a year a
   pool of about $60M to $150M is more likely, $0.15M to $0.75M a launch,
   against the earlier analysis's $0.1M to $0.2M [ESTIMATE]. Confidence: low to
   medium; medium on the order of magnitude.
5. **Payload by orbit, and the best pad.** Rocket Lab publishes up to 300 kg to
   lower orbits and 200 kg to a circular 500 km SSO, raised in August 2020 from
   225 kg and 150 kg by better batteries. The 300 kg most likely sits at the low
   end of the user's guide's chart for a 180 km perigee orbit at 39 degrees,
   launched due east from Mahia [ESTIMATE]; no curve points were readable. From
   Mahia, SSO is flown directly, without a dogleg, so the 100 kg drop is the
   orbit's: about 70 to 82% the Earth's spin (a 429 m/s insertion gap; the swing itself is 421 m/s) and 18 to 30% the
   higher altitude; the site's share is about nil [DERIVED]. **A pad at the best
   location gives Electron about the same 200 kg to a 500 km SSO**: a
   high-latitude pad saves only 4 to 7 m/s on a direct SSO launch, about 1 kg
   [DERIVED, ESTIMATE on the exchange ratio]. A new pad buys cadence, schedule
   and reach to orbits Mahia's corridors cannot fly, not SSO payload.
   Confidence: high on the published figures and the physics, medium on the
   300 kg reference orbit.
6. **The measurement.** The Earth's surface speed is 465.1 m/s at the equator,
   360.6 at Mahia, 367.8 at Wallops, 250.9 at Kodiak and 166.3 at Andøya; a
   due-east launch gains all of it, while a direct launch into a 97.4 degree SSO
   gives up 60 m/s from every latitude, so the swing is 421 m/s at Mahia, 311 at
   Kodiak and 226 at Andøya [DERIVED]
   (`research/rocket_lab/electron/scale/measurements/earth_rotation_by_latitude_12_08.txt`).

## Key figures

| Item | Value | Basis | Source |
|---|---|---|---|
| LC-1 licensed launch rate | up to 120 a year; once every 72 hours over 30 years | [FACT] (RL twice, REG); the 72 h and 30 years [FACT-SS] | [PUG v6.5](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873); [RL release, 2022](https://space-travel.com/rocket-lab-officially-opens-third-launch-pad-next-launch-within-a-week-999/); [Wairoa District Council, 2018](https://wairoadc.govt.nz/our-council/news/article/236/mahia-still-number-one-for-rocket-lab-launches); [WIKI LC-1](https://en.wikipedia.org/wiki/Mahia_LC-1A) |
| 120 a year as an interval | 365 / 120 = 3.04 days, about 72 h | [DERIVED] | the row above |
| LC-2 launch rate | 8 missions a year licensed (FY2025 10-K; 9 in FY2024; 12 the 2018 plan) | [FACT-SS] each | `research/rocket_lab/electron/scale/cadence/08_licences_sites_and_supply_at_scale.md`, § 1.2; [PUG v6.5](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873); [Virginia Business, 2018](https://virginiabusiness.com/wallops-launch-site-will-be-companys-first-in-u-s/) |
| Rocket Lab's stated total | more than 130 launch opportunities a year (LC-1 and LC-2) | [FACT-SS] (RL, repeated in 2019 and 2020) | [PUG v6.5](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873); [satnews, 2019](https://satnews.com/2019/12/12/rocket-lab-opens-their-launch-complex-2-in-the-u-s/); [SpacePolicyOnline, 2020](https://spacepolicyonline.com/news/faa-approves-rocket-labs-operator-license-for-wallops-launch-complex/) |
| Wallops site-wide | 18 launches a year authorized, 6 liquid-fuelled; 52 proposed (outcome not found) | [FACT-SS] (NASA via PRESS, 2024) | [TechCrunch, 2024-05-03](https://techcrunch.com/2024/05/03/nasa-is-expanding-its-wallops-island-facility-to-support-three-times-as-many-launches/) |
| Kodiak site-wide | 9 launches a year; 36 requested, not approved (2026-10) | [FACT-SS] (REG via PRESS) | [New Space Economy, 2026-10-29](https://newspaceeconomy.ca/2026/10/29/kodiak-spaceport-adds-pads-and-upgrades-payload-processing/) |
| Electron's licensed sites, once LC-4 flies | at most 137 a year (120 + 8 + 9), 164 if Kodiak gets 36; 128 today; Wallops' and Kodiak's allowances are shared with other users | [DERIVED] | the rows above |
| LC-1 launches | 88: Pad A 46, Pad B 42 (as of 2026-11-27); 19 in 2026 | [FACT-SS] each | [WIKI LC-1](https://en.wikipedia.org/wiki/Mahia_LC-1A); [Orbital Radar, 2026-12-08](https://orbitalradar.com/spaceports/mahia) |
| Electron launches, all pads | 101, 9 of them HASTE (late November 2026); the 100th on 2026-11-14 from LC-1 | [FACT] (about 100 by mid-November); the 101 and the HASTE count [FACT-SS] | [WIKI Electron](https://en.wikipedia.org/wiki/Electron_(rocket)); [RL release via Finviz](https://finviz.com/news/422837/rocket-lab-hits-100-electron-launches-fastest-commercial-rocket-to-reach-the-milestone) |
| LC-2 launches | about 13, HASTE included | [DERIVED: 101 − 88] | the two rows above |
| LC-1 dates | ground broken 2015-12; opened 2016-09-26; first launch 2017-05-25 (Pad A) | [FACT] | [WIKI LC-1](https://en.wikipedia.org/wiki/Mahia_LC-1A); [Satellite Today, 2016-09-27](https://www.satellitetoday.com/finance/2016/09/27/rocket-lab-completes-first-orbital-launch-complex/) |
| LC-1B dates | announced 2019-12-19; completion announced 2022-02-23; first launch 2022-02-28 | [FACT] | [WIKI LC-1](https://en.wikipedia.org/wiki/Mahia_LC-1A); [RL release, 2022](https://space-travel.com/rocket-lab-officially-opens-third-launch-pad-next-launch-within-a-week-999/) |
| LC-2 dates | built 2019-02 to 2019-12 (10 months), opened 2019-12-12; FAA operator licence (5 years) 2020; first launch 2023-01-24 | [FACT] | [satnews, 2019](https://satnews.com/2019/12/12/rocket-lab-opens-their-launch-complex-2-in-the-u-s/); [SpacePolicyOnline, 2020](https://spacepolicyonline.com/news/faa-approves-rocket-labs-operator-license-for-wallops-launch-complex/); [WIKI Electron](https://en.wikipedia.org/wiki/Electron_(rocket)) |
| LC-2 cost | $20M complex, Rocket Lab with Virginia Space; a $5M Virginia grant (planned, 2018) | [FACT-SS] (Space.com and GeekWire report the same $20M; both refused fetch) | [Virginia Business, 2018-12-31](https://virginiabusiness.com/wallops-launch-site-will-be-companys-first-in-u-s/) |
| LC-1 and LC-1B cost | not disclosed; Pad B shares Pad A's hangar, road and range control | [UNKNOWN]; [FACT-SS] (RL) | [RL release, 2022](https://space-travel.com/rocket-lab-officially-opens-third-launch-pad-next-launch-within-a-week-999/) |
| LC-2 staffing (plan) | 30 standing jobs at pay in the mid-$80,000s; up to 100 people in a 1 to 2 week launch period | [FACT-SS] (RL, 2018) | [Virginia Business, 2018-12-31](https://virginiabusiness.com/wallops-launch-site-will-be-companys-first-in-u-s/) |
| Fastest turnaround, one site | 37 h 40 min: LC-1, 2025-06-26 17:28 UTC to 2025-06-28 07:08 UTC | [DERIVED] from RL's two launch times | [satnews, 2025-06-28](https://satnews.com/2025/06/28/rocket-lab-launches-symphony-in-the-stars-and-makes-new-launch-record-of-two-launches-under-48-hours/) |
| Fastest, two sites | two missions within 24 h (LC-2 HASTE and LC-1, November 2024) | [FACT-SS] | [TechCrunch, 2024-11-25](https://techcrunch.com/2024/11/25/rocket-lab-nails-two-missions-within-24-hours-one-in-each-hemisphere) |
| Same-pad interval flown, shortest | 6 d 21 h 17 min (about 53 a year) | [DERIVED] from the launch log | 08 § 2.2 |
| LC-1 inclinations | 39 to 120 degrees directly; Rocket Lab also states sun-synchronous down to 30 degrees | [FACT] (39 degrees, three sources); [FACT-SS] (120 and 30 degrees, RL) | [PUG v6.5](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873); [Satellite Today, 2016](https://www.satellitetoday.com/finance/2016/09/27/rocket-lab-completes-first-orbital-launch-complex/); [Orbital Radar](https://orbitalradar.com/spaceports/mahia); [RL release, 2022](https://space-travel.com/rocket-lab-officially-opens-third-launch-pad-next-launch-within-a-week-999/) |
| LC-2 inclinations | 38 to 60 degrees | [FACT] | [PUG v6.5](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873); `research/rocket_lab/neutron/sso_from_virginia_feasibility.md` § 2.1 |
| Alaska, LC-4 | two pads at Kodiak; the first under construction, due 2027-01; the second planned; first launch (suborbital) 2027 | [FACT] | [Air & Space Forces, 2026-07-27](https://www.airandspaceforces.com/space-force-rocket-lab-suborbital-launches-alaska-spaceport/); [KMXT via Alaska Public, 2026-07-29](https://alaskapublic.org/news/2026-07-29/rocket-lab-to-do-missile-defense-testing-at-kodiak-island-spaceport); [Exterra, 2026-08-18](https://www.exterrajsc.com/p/deployable-launch-system-aims-to); [New Space Economy, 2026-10-29](https://newspaceeconomy.ca/2026/10/29/kodiak-spaceport-adds-pads-and-upgrades-payload-processing/); [Q3 2026 call](https://www.mitrade.com/insights/news/live-news/article-8-2246127-20261110) |
| Kodiak funding | about $22M federal, for upgrades at the spaceport | [FACT-SS] (REG via PRESS) | [New Space Economy, 2026-10-29](https://newspaceeconomy.ca/2026/10/29/kodiak-spaceport-adds-pads-and-upgrades-payload-processing/) |
| Space Force contract | $266M: 12 suborbital launches plus 6 options, through 2028, mostly from Kodiak | [FACT] | [Air & Space Forces](https://www.airandspaceforces.com/space-force-rocket-lab-suborbital-launches-alaska-spaceport/); [Stripes, 2026-07-28](https://www.stripes.com/branches/space_force/2026-07-28/rocket-lab-pentagon-alaska-launches-22386077.html); [KMXT via Alaska Public](https://alaskapublic.org/news/2026-07-29/rocket-lab-to-do-missile-defense-testing-at-kodiak-island-spaceport) |
| Andøya second orbital pad | about NOK 650M (about EUR 60M), state-owned; proposed 2026-10 | [FACT-SS] | [Space Launch Schedule, 2026-10-01](https://www.spacelaunchschedule.com/space-news/norwegian-government-proposes-paying-for-second-andoya-launch-pad/) |
| One pad's yearly capacity | about 60 a year at LC-1's licence | [DERIVED: 120 / 2] | the LC-1 row |
| Pads for 200 to 400 a year | about 4 to 8 at 50 to 60 a pad | [DERIVED] | this row's arithmetic |
| Electron factory | designed for 52 a year; one rocket every 8 work days (2026-11) | [FACT-SS] each (RL calls) | [Q1 2026 call](https://www.fool.com/earnings/call-transcripts/2026/05/08/rocket-lab-rklb-q1-2026-earnings-transcript/); [Q3 2026 call](https://www.mitrade.com/insights/news/live-news/article-8-2246127-20261110) |
| Cost of revenue, line through FY2020 to FY2025 | $14M to $24M a year fixed + $4.4M to $4.9M a launch | [DERIVED] | 10-K figures in `research/valuation/rklb_baseline_financials.md` § 2 and § 3b |
| The CFO's nut remark | 24 HASTE launches a year; read as about $110M to $122M a year, a wider scope than the pool inside cost of revenue: $110M / 24 = $4.58M a launch cannot sit inside the $4.9M measure (S1 § 8 (b)); wave 2 (05 § 1.2) reads it as a gross-margin statement, not a size for fixed costs, and takes operating costs from an allocation rule (05 § 1.3) | [ESTIMATE] | [Q1 2026 call](https://www.fool.com/earnings/call-transcripts/2026/05/08/rocket-lab-rklb-q1-2026-earnings-transcript/); [Air & Space Forces](https://www.airandspaceforces.com/space-force-rocket-lab-suborbital-launches-alaska-spaceport/) ($190M for 20 HASTE) |
| Fixed pool at 200 to 400 a year | about $60M to $150M; $0.15M to $0.75M a launch | [ESTIMATE] | § 3.6 |
| Payload to lower orbits | up to 300 kg (225 kg before August 2020) | [FACT] | [Space Connect, 2020-08-06](https://www.spaceconnectonline.com.au/launch/4469-rocket-lab-increases-payload-for-electron-rocket-to-enable-interplanetary-missions); [WIKI Electron](https://en.wikipedia.org/wiki/Electron_(rocket)); [PUG v6.5](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873) |
| Payload to 500 km SSO | 200 kg, circular (150 kg before August 2020) | [FACT] | the same three |
| The 300 kg reference orbit | likely a 180 km perigee orbit at 39 degrees, due east from Mahia | [ESTIMATE] (from the guide's chart caption) | [PUG v6.5](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873) |
| The Earth's surface speed | equator 465.1; Mahia 360.6; Wallops 367.8; Kodiak 250.9; Andøya 166.3 m/s | [DERIVED] | measurement |
| The spin's share in a 97.4 degree SSO | −60 m/s from every latitude | [DERIVED] | measurement |
| The LEO-to-SSO drop (100 kg), split | spin 70 to 82%; altitude 18 to 30%; site about nil from Mahia | [DERIVED] (exchange ratio [ESTIMATE]) | measurement |
| Electron's exchange ratio | 0.16 to 0.19 kg per m/s | [ESTIMATE] | measurement |
| Best pad to SSO | about 200 kg to 500 km; Kodiak or Andøya save 4 to 7 m/s, about 1 kg | [DERIVED] / [ESTIMATE] | measurement |

## 1. Electron's pads today

### 1.1 The three pads

| Pad | Built | First launch | Cost | Launches (to late Nov 2026) |
|---|---|---|---|---|
| LC-1A, Mahia, NZ (39.262 S) | ground broken 2015-12, complex opened 2016-09-26 | 2017-05-25 | not disclosed [UNKNOWN] | 46 |
| LC-1B, Mahia, NZ | announced 2019-12-19, completion announced 2022-02-23 | 2022-02-28 | not disclosed; shares Pad A's infrastructure | 42 |
| LC-2, Wallops, VA (37.834 N) | 2019-02 to 2019-12 (10 months), opened 2019-12-12 | 2023-01-24 | $20M with Virginia Space, $5M Virginia grant (plan, 2018) | about 13 [DERIVED] |

- **LC-1** is Rocket Lab's private complex on the Māhia Peninsula: construction
  began in December 2015 and the complex opened on 26 September 2016; the first
  Electron flew from Pad A on 25 May 2017 ([WIKI LC-1](https://en.wikipedia.org/wiki/Mahia_LC-1A);
  [Satellite Today, 2016](https://www.satellitetoday.com/finance/2016/09/27/rocket-lab-completes-first-orbital-launch-complex/))
  [FACT]. The 2016 complex was a processing hangar and a 50-ton launch
  platform that tilts the rocket upright (Satellite Today) [FACT-SS]. Its
  coordinates, 39.262 S, 177.865 E, are the user's guide's
  ([PUG v6.5](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873)).
- **LC-1B**: Rocket Lab began it in December 2019 and announced it complete on
  23 February 2022; its first launch was on 28 February 2022 ([WIKI LC-1](https://en.wikipedia.org/wiki/Mahia_LC-1A);
  [RL release, 2022](https://space-travel.com/rocket-lab-officially-opens-third-launch-pad-next-launch-within-a-week-999/))
  [FACT]. Rocket Lab says Pad B copies Pad A's systems and layout and shares its
  vehicle integration hangar, the road to the pad and the range control
  facility, so the second pad doubled the complex's capacity on a concrete
  area smaller than a tennis court, built with more than 50 local workers (RL
  release) [FACT-SS]. No cost was given.
- **LC-2**: Rocket Lab chose Wallops in 2018, built LC-2 from February
  to December 2019 and opened it on 12 December 2019
  ([satnews, 2019](https://satnews.com/2019/12/12/rocket-lab-opens-their-launch-complex-2-in-the-u-s/);
  [SpacePolicyOnline, 2020](https://spacepolicyonline.com/news/faa-approves-rocket-labs-operator-license-for-wallops-launch-complex/))
  [FACT]. Rocket Lab and Virginia Space were to build the $20M complex together,
  with a $5M grant from Virginia's Transportation Partnership Opportunity Fund
  ([Virginia Business, 2018-12-31](https://virginiabusiness.com/wallops-launch-site-will-be-companys-first-in-u-s/))
  [FACT-SS: the final cost was not found; Space.com and GeekWire carry the same
  $20M in search results but refused fetch]. Its FAA launch operator licence,
  good for five years of launches, came in 2020 (SpacePolicyOnline) [FACT-SS].
  The first launch waited until 24 January 2023
  ([WIKI Electron](https://en.wikipedia.org/wiki/Electron_(rocket))) [FACT-SS];
  the repository ties the wait to NASA's autonomous flight termination system
  (`research/rocket_lab/neutron/sso_from_virginia_feasibility.md` § 2.3).
- **Launches flown.** LC-1 counts 88, 46 from Pad A and 42 from Pad B, in
  Wikipedia's infobox as last edited 2026-11-27 ([WIKI LC-1](https://en.wikipedia.org/wiki/Mahia_LC-1A))
  [FACT-SS], and 19 so far in 2026 ([Orbital Radar](https://orbitalradar.com/spaceports/mahia))
  [FACT-SS]. Electron has flown 101 times, 9 of them suborbital HASTE
  ([WIKI Electron](https://en.wikipedia.org/wiki/Electron_(rocket))), its 100th
  on 14 November 2026 from LC-1 ([RL via Finviz](https://finviz.com/news/422837/rocket-lab-hits-100-electron-launches-fastest-commercial-rocket-to-reach-the-milestone))
  [FACT]. So LC-2 has flown about 13 [DERIVED: 101 − 88; the two pages may
  differ by a launch in date], most of them HASTE, which flies from Virginia
  ([TechCrunch, 2024](https://techcrunch.com/2024/11/25/rocket-lab-nails-two-missions-within-24-hours-one-in-each-hemisphere)).

### 1.2 The licensed launch rate

**Yes: up to 120 launches a year at LC-1.** Rocket Lab's user's guide says the
complex is FAA-licensed and can support up to 120 launches a year, and that
LC-2 can support up to 12 missions a year
([PUG v6.5](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873)); LC-2 is today licensed for 8: the FY2025 10-K says it "is currently licensed to launch 8 missions per year" (the FY2024 10-K said 9; 12 was the 2018 plan; `research/rocket_lab/electron/scale/cadence/08_licences_sites_and_supply_at_scale.md`, § 1.2);
its 2022 release repeats the 120 for LC-1
([RL release, 2022](https://space-travel.com/rocket-lab-officially-opens-third-launch-pad-next-launch-within-a-week-999/));
the Wairoa District Council, Mahia's council, reported in 2018 that Rocket Lab
is licensed for up to 120 launches a year there
([Wairoa DC, 2018](https://wairoadc.govt.nz/our-council/news/article/236/mahia-still-number-one-for-rocket-lab-launches))
[FACT]. Wikipedia gives the licence as a launch at most every 72 hours for 30
years ([WIKI LC-1](https://en.wikipedia.org/wiki/Mahia_LC-1A)) [FACT-SS],
which is the same rate: 365 / 120 = 3.04 days [DERIVED]. The instrument: the Mahia lease deed (cl. 9.3) records consents "that permit up to 120 launches per year" (08 § 1.1). For LC-2, Rocket Lab planned one launch a
month, 12 a year ([Virginia Business, 2018](https://virginiabusiness.com/wallops-launch-site-will-be-companys-first-in-u-s/))
[FACT-SS: Rocket Lab, in two documents]; the Wallops range itself authorizes 18 launches a year,
only 6 of them liquid-fuelled, and NASA's proposed expansion study would raise
that to 52 ([TechCrunch, 2024-05-03](https://techcrunch.com/2024/05/03/nasa-is-expanding-its-wallops-island-facility-to-support-three-times-as-many-launches/))
[FACT-SS]; whether its final assessment (projected for December 2025) was
issued was not found [UNKNOWN]. Rocket Lab sums its two sites as more than 130
launch opportunities a year (PUG v6.5; [satnews, 2019](https://satnews.com/2019/12/12/rocket-lab-opens-their-launch-complex-2-in-the-u-s/);
[SpacePolicyOnline, 2020](https://spacepolicyonline.com/news/faa-approves-rocket-labs-operator-license-for-wallops-launch-complex/))
[FACT-SS: Rocket Lab's own figure, repeated].

### 1.3 The fastest turnaround flown

- **One site:** two Electrons from LC-1 at 17:28 UTC on 26 June and 07:08 UTC
  on 28 June 2025, which Rocket Lab called its fastest turnaround from LC-1
  ([satnews, 2025-06-28](https://satnews.com/2025/06/28/rocket-lab-launches-symphony-in-the-stars-and-makes-new-launch-record-of-two-launches-under-48-hours/))
  [FACT-SS]: 37 h 40 min apart [DERIVED]. The release does not name the pads;
  with two pads, Rocket Lab says, there is no pad recycle time between missions
  ([RL release, 2022](https://space-travel.com/rocket-lab-officially-opens-third-launch-pad-next-launch-within-a-week-999/)),
  so the pair most likely used both.
- **Two sites:** two missions within 24 hours in November 2024, a HASTE from
  Virginia and a Kinéis launch from Mahia
  ([TechCrunch, 2024-11-25](https://techcrunch.com/2024/11/25/rocket-lab-nails-two-missions-within-24-hours-one-in-each-hemisphere))
  [FACT-SS].
- **Same pad:** the shortest interval flown is 6 d 21 h 17 min (LC-1B, 2026-09-19 to 2026-09-26), about 53 a year [DERIVED] from the launch log (08 § 2.2).
- **Not a turnaround:** VICTUS HAZE (June 2026) flew 16 h 42 min after the
  Space Force's notice to launch, a responsive-launch record (the headline of
  Rocket Lab's release, seen in search results only) [FACT-SS]; the Q3 2026
  call's transcript gives 15 h 42 min, probably the same event
  mistranscribed.

### 1.4 The inclinations each reaches

- **LC-1:** 39 to 120 degrees on direct trajectories, others on request
  ([PUG v6.5](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873));
  39 degrees through sun-synchronous in 2016 ([Satellite Today](https://www.satellitetoday.com/finance/2016/09/27/rocket-lab-completes-first-orbital-launch-complex/);
  [Orbital Radar](https://orbitalradar.com/spaceports/mahia)) [FACT]. Rocket
  Lab's 2022 release puts the range at sun-synchronous down to 30 degrees
  ([RL release, 2022](https://space-travel.com/rocket-lab-officially-opens-third-launch-pad-next-launch-within-a-week-999/))
  [FACT-SS]. A direct launch reaches no inclination below its site's latitude
  (39.26 degrees), so 30 to 39 degrees needs a dogleg or a plane change, at a
  payload cost not published [UNKNOWN]. New Zealand's 2018 regulations widened
  the sea areas where launch debris may fall, to the north, east and south,
  which Rocket Lab's chief executive said gave Mahia the widest range of launch
  azimuths of any site ([Hawke's Bay Today, 2018-05-24](https://www.nzherald.co.nz/hawkes-bay-today/news/rocket-labs-hawkes-bay-launch-site-to-expand-launch-options/GS2FAM6NS52VWZVAEBGADR54WY))
  [FACT-SS].
- **LC-2:** 38 to 60 degrees ([PUG v6.5](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873);
  the Wallops range's corridor in `research/rocket_lab/neutron/sso_from_virginia_feasibility.md` § 2.1)
  [FACT]. SSO is not offered from LC-2.

## 2. New pads

### 2.1 Alaska: Launch Complex 4 at Kodiak

The investor recalled that Rocket Lab is building a pad in Alaska. It is, at
the state-owned Pacific Spaceport Complex - Alaska (PSCA) on Kodiak Island
(57.435 N). The record, by date:

| Date | What | Source |
|---|---|---|
| 2026-02 | About $22M in federal funding for upgrades at the spaceport (KMXT's February report) | [New Space Economy, 2026-10-29](https://newspaceeconomy.ca/2026/10/29/kodiak-spaceport-adds-pads-and-upgrades-payload-processing/) |
| 2026-07-21/27 | The Space Force awards Rocket Lab $266M for 12 suborbital launches with 6 options, through 2028, most of them from a new Rocket Lab site at Kodiak; Rocket Lab names it its fourth location and says Alaska opens high-inclination, polar and sun-synchronous orbits | [Air & Space Forces, 2026-07-27](https://www.airandspaceforces.com/space-force-rocket-lab-suborbital-launches-alaska-spaceport/); [Stripes, 2026-07-28](https://www.stripes.com/branches/space_force/2026-07-28/rocket-lab-pentagon-alaska-launches-22386077.html) |
| 2026-07-29 | The spaceport's chief executive, John Oberst: the spaceport is building a launch pad dedicated to Rocket Lab; the spaceport already has six pads | [KMXT via Alaska Public, 2026-07-29](https://alaskapublic.org/news/2026-07-29/rocket-lab-to-do-missile-defense-testing-at-kodiak-island-spaceport) |
| 2026-08-05 | A Rocket Lab spokesperson: HASTE and Electron use the same launch infrastructure, and Alaska opens the door to orbital launch | [Defense One, 2026-08-05](https://www.defenseone.com/technology/2026/08/can-alaskan-spaceport-ease-pentagons-launch-bottleneck/415238/) |
| 2026-08-10 | Rocket Lab unveils GHOST, a launch system packed in shipping containers (rocket, launch infrastructure, ground equipment, range control) for Electron and HASTE; its first site is Launch Complex 4 at Kodiak, with two pads planned for high-frequency campaigns, six pads in all for the company; first operation a suborbital launch from Alaska in 2027 | [Exterra, 2026-08-18](https://www.exterrajsc.com/p/deployable-launch-system-aims-to) (Rocket Lab's release) |
| 2026-10-26 | Oberst: the Rocket Lab pad is under construction, completion expected January 2027; a second pad planned; the spaceport allows 9 launches a year and has asked for 36 | [New Space Economy, 2026-10-29](https://newspaceeconomy.ca/2026/10/29/kodiak-spaceport-adds-pads-and-upgrades-payload-processing/) (citing KMXT) |
| 2026-11-09 | Rocket Lab's chief executive on the Q3 call: two pads side by side at Alaska, high capacity, on track for launches in 2027 | [Q3 2026 call](https://www.mitrade.com/insights/news/live-news/article-8-2246127-20261110) |

So: **yes** [FACT]. LC-4's pads are Rocket Lab's fifth and sixth (LC-3 at
Wallops is Neutron's) and Electron's fourth and fifth. Their first job is
suborbital HASTE for missile-defense tests; orbital Electron from Kodiak is
described as possible, not announced or dated [FACT]. Stripes (July 2026)
reported the first Alaska launch for the end of 2026; the later sources say
2027 [FACT: the date moved]. The $22M is federal money for the spaceport's
upgrades; the reporting warns it may overlap other Alaska totals and does not
give Rocket Lab's own spend [FACT-SS; Rocket Lab's share UNKNOWN].
Wikipedia's Electron page describes LC-4 as already built in July 2026; the
spaceport's October statement (under construction) supersedes it.

### 2.2 Any other new Electron pad

None found as of 2026-12-08. GHOST is pitched for allied nations wanting
sovereign launch as well, but no second GHOST site was named
([Exterra](https://www.exterrajsc.com/p/deployable-launch-system-aims-to);
[Air & Space Forces](https://www.airandspaceforces.com/space-force-rocket-lab-suborbital-launches-alaska-spaceport/))
[FACT-SS]. The searches for this topic were capped at 20; a fresh sweep for
2026 Electron site news outside Alaska was not run.

### 2.3 The high-latitude sites and who flies from them

| Site | Latitude | Who flies or plans to | Licensed rate | Status |
|---|---|---|---|---|
| Kodiak, PSCA (Alaska Aerospace Corporation, state-owned) | 57.435 N | Athena I (2001), Minotaur IV (2010), Astra Rocket 3 (orbit in November 2021; 2022), ABL RS1 (failed, January 2023); Rocket Lab LC-4 next | 9 a year site-wide; 36 requested | nine orbital missions since 1998 ([Defense One](https://www.defenseone.com/technology/2026/08/can-alaskan-spaceport-ease-pentagons-launch-bottleneck/415238/)); polar and high-inclination by design |
| SaxaVord, Shetland, UK | 60.818 N | Rocket Factory Augsburg (RFA One), Skyrora (suborbital); ABL earlier | site up to 30 a year; RFA One 10 a year, at most 2 a month | first orbital launch planned for 2026 (status not checked); northbound polar and SSO |
| Esrange, Sweden (SSC) | 67.894 N | Firefly Alpha, Perigee Blue Whale 1 (planned) | not found | orbital pad LC-3 inaugurated 2023-01-13; no orbital launch yet, per Wikipedia |
| Andøya Spaceport, Norway | 69.109 N | Isar Aerospace Spectrum (its first flight ended 30 s after liftoff; its second reached orbit on 2026-09-05); RFA leases the second pad | not found | polar and SSO |

Sources: [WIKI PSCA](https://en.wikipedia.org/wiki/Pacific_Spaceport_Complex_%E2%80%93_Alaska);
[New Space Economy](https://newspaceeconomy.ca/2026/10/29/kodiak-spaceport-adds-pads-and-upgrades-payload-processing/);
[WIKI SaxaVord](https://en.wikipedia.org/wiki/SaxaVord_Spaceport);
[WIKI Esrange](https://en.wikipedia.org/wiki/Esrange);
[WIKI Andøya Space](https://en.wikipedia.org/wiki/And%C3%B8ya_Space). The
repository already holds that the US divides polar and SSO launches to
Vandenberg and Kodiak and mid-inclination to Wallops and the Cape
(`research/rocket_lab/neutron/sso_from_virginia_feasibility.md` § 2.1) [FACT there]. Each row's facts are
[FACT-SS] (Wikipedia) except Kodiak's licensed rate and Rocket Lab's pads.

### 2.4 What a small-launch pad costs

| Pad | Cost | Basis | Source |
|---|---|---|---|
| Rocket Lab LC-2, a whole site (pad, hangar, ground systems) | $20M with Virginia Space, $5M of it a state grant (planned, 2018) | [FACT-SS] | [Virginia Business](https://virginiabusiness.com/wallops-launch-site-will-be-companys-first-in-u-s/) |
| Rocket Lab LC-1B, a pad added beside LC-1A | not disclosed; shares the hangar, road and range control | [UNKNOWN] | [RL release, 2022](https://space-travel.com/rocket-lab-officially-opens-third-launch-pad-next-launch-within-a-week-999/) |
| Rocket Lab LC-1, the first complex | not disclosed; about nine months to build | [UNKNOWN]; dates [FACT] | [WIKI LC-1](https://en.wikipedia.org/wiki/Mahia_LC-1A) |
| Kodiak, the 2026 upgrades (one pad refurbished, another built, per one report) | about $22M federal | [FACT-SS] | [New Space Economy](https://newspaceeconomy.ca/2026/10/29/kodiak-spaceport-adds-pads-and-upgrades-payload-processing/) |
| Kodiak, the repairs after the 2014 failure | $26M to $29M (state insurance) | [FACT-SS] | [WIKI PSCA](https://en.wikipedia.org/wiki/Pacific_Spaceport_Complex_%E2%80%93_Alaska) |
| Andøya, two orbital pads (2021 package) | NOK 365.6M | [FACT-SS] | [WIKI Andøya Space](https://en.wikipedia.org/wiki/And%C3%B8ya_Space) |
| Andøya, the proposed second orbital pad (2026) | about NOK 650M, about EUR 60M | [FACT-SS] | [Space Launch Schedule, 2026-10-01](https://www.spacelaunchschedule.com/space-news/norwegian-government-proposes-paying-for-second-andoya-launch-pad/) |
| SaxaVord, the UK launch programme's grants | GBP 23.5M (UK Space Agency); $137M of private debt for the spaceport | [FACT-SS] | [WIKI SaxaVord](https://en.wikipedia.org/wiki/SaxaVord_Spaceport) |
| GHOST, Rocket Lab's containerized site | not disclosed | [UNKNOWN] | [Exterra](https://www.exterrajsc.com/p/deployable-launch-system-aims-to) |

Reading [ESTIMATE]: a small-launch pad costs in the tens of millions of
dollars, about $10M to $60M, with Rocket Lab's own whole site at the low end
($20M) and an extra pad at an existing complex below that, since most of a
site's cost (hangar, roads, range control) is shared. Spread over a pad's
life, this is small: $20M over 10 years at 50 launches a year is $40,000 a
launch [DERIVED, the life and rate assumed]. The investor's "if you do another
pad, it's insignificant" holds for the pad's capital [ESTIMATE]; the running
costs of a new site are the larger item (§ 3).

### 2.5 How many launches a year one pad carries

- **The licences set the number, not the hardware.** LC-1's 120 a year across
  two pads is about 60 a pad [DERIVED]; LC-2's 12 a year sits inside Wallops'
  site-wide 18; Kodiak's site allows 9 (36 asked); SaxaVord licenses 30 for its
  site and 10 a year for RFA One (§ 1.2, § 2.3).
- **Rocket Lab's view.** In May 2026 its chief executive said the Electron
  factory was built for 52 a year, that the two LC-1 pads and the Wallops pad
  are not a constraint at that rate, and that going past 52 a year needs more
  real estate and a bigger factory
  ([Q1 2026 call](https://www.fool.com/earnings/call-transcripts/2026/05/08/rocket-lab-rklb-q1-2026-earnings-transcript/))
  [FACT-SS]. In November 2026 he called Alaska's two pads high-capacity and
  Rocket Lab's pads, in general, ample
  ([Q3 2026 call](https://www.mitrade.com/insights/news/live-news/article-8-2246127-20261110))
  [FACT-SS].
- **What has flown.** LC-1, two pads: 19 launches in 2026 to 2026-12-08
  ([Orbital Radar](https://orbitalradar.com/spaceports/mahia)) [FACT-SS]; the
  fastest pair 37 h 40 min apart (§ 1.3).
- **So** [ESTIMATE]: plan on about 50 to 60 launches a year per pad, which
  Rocket Lab's licence implies; a pad's hardware can likely turn faster, but no
  same-pad record shows it. At that rate 200 to 400 a year needs about 4 to 8
  Electron pads [DERIVED]; Rocket Lab will have 5 once LC-4's two are built
  (LC-1A, LC-1B, LC-2 and LC-4's pair). The licensed allowances of today's sites
  sum to at most 137 a year once LC-4 flies (128 today), or 164 if Kodiak gets 36 [DERIVED].

## 3. The fixed pool of an Electron launch operation

Rocket Lab does not report a fixed pool. Its 10-K gives Launch Services'
revenue and gross profit but allocates no operating costs, assets or capital
spending to segments (`research/valuation/rklb_baseline_financials.md` § 3b
and its open question 1) [FACT there]. What follows brackets the pool three
ways: what Rocket Lab says, a line through the filings, and one site's
staffing.

### 3.1 What Rocket Lab says

- On the Q3 2026 call (2026-11-09) the CFO tied Electron's margin gains to
  absorbing fixed costs over more launches, and the chief executive named
  facilities, headcount and overhead (factories, launch sites, barges) as what
  drives much of a vehicle's cost
  ([Q3 2026 call](https://www.mitrade.com/insights/news/live-news/article-8-2246127-20261110))
  [FACT-SS].
- On the Q1 2026 call (May 2026) the CFO said that 24 HASTE launches a year
  "covers the nut" for the Electron business, which he wants HASTE to anchor
  at Rocket Lab's target margins
  ([Q1 2026 call](https://www.fool.com/earnings/call-transcripts/2026/05/08/rocket-lab-rklb-q1-2026-earnings-transcript/))
  [FACT-SS].
- A private range at LC-1 avoids the range fees and overheads of shared sites
  ([RL release, 2022](https://space-travel.com/rocket-lab-officially-opens-third-launch-pad-next-launch-within-a-week-999/))
  [FACT-SS].

### 3.2 A line through the filings [DERIVED]

Launch Services' cost of revenue is its revenue less its gross profit (10-K
figures in `research/valuation/rklb_baseline_financials.md` § 2 and § 3b; the
launch counts are that file's: vehicles for 2020 to 2022, launch missions with
HASTE for 2023 to 2025):

| Fiscal year | Cost of revenue | Launches | Cost of revenue a launch |
|---|---|---|---|
| FY2020 | $45.9M | 7 | $6.55M |
| FY2021 | $53.8M | 6 | $8.97M |
| FY2022 | $67.6M | 9 | $7.52M |
| FY2023 | $63.8M | 10 | $6.38M |
| FY2024 | $90.8M | 16 | $5.67M |
| FY2025 | $117.8M | 21 | $5.61M |

Least-squares lines (cost of revenue against launches): FY2020 to FY2025,
$21.7M + $4.48M a launch; FY2022 to FY2025, $23.6M + $4.39M; FY2023 to
FY2025, $14.2M + $4.89M. So the part of cost of revenue that does not move with
launches is about $14M to $24M a year, and each launch adds about $4.4M to
$4.9M. Four caveats make the intercept a floor on the pool, not the pool: cost
of revenue holds no operating costs (sustaining engineering, general and
administrative); absorption accounting loads the factory's fixed overhead into
each vehicle's cost, so some fixed cost sits in the slope; learning, price and
mix (HASTE, kick stage) move the points; and the counts change convention in
2023.

### 3.3 What the nut implies [ESTIMATE]

HASTE sells at about $9.5M a launch [DERIVED: the Pentagon test office's
March 2026 order of $190M for 20 HASTE launches, [Air & Space Forces](https://www.airandspaceforces.com/space-force-rocket-lab-suborbital-launches-alaska-spaceport/)].
Taking the line's $4.4M to $4.9M as the cost of one more launch, each HASTE
launch leaves about $4.6M to $5.1M, and 24 leave about $110M to $122M a year.
If that is the nut, the Electron business's whole fixed pool, operating costs
included, is of order $100M a year at today's 20 to 25 launches. It rests on
one sentence whose meaning (fixed costs alone, or fixed costs and a target
margin) is not spelled out; low confidence.

Wave 2 (`research/rocket_lab/electron/scale/economics/05_electron_full_cost_and_record.md`, § 1.2) reads the remark in full context as a gross-margin statement (24 HASTE launches a year for target gross margins), not a size for the business's fixed costs; operating costs come from an allocation rule (05 § 1.3).


The reading moves with HASTE's own cost: at M4's variable ($3.23M to $4.32M) in
place of the slope, 24 launches leave $124M to $150M; at a HASTE margin like
Electron's 43.7% (document 02 § 2.3: "a similar margin percentage"), about
$100M.

### 3.4 One site's crews

Rocket Lab's 2018 plan for LC-2 was about 30 standing jobs at pay in the
mid-$80,000s, rising to as many as 100 people over a launch period of one to
two weeks ([Virginia Business, 2018-12-31](https://virginiabusiness.com/wallops-launch-site-will-be-companys-first-in-u-s/))
[FACT-SS]. That is about $2.6M a year in pay [DERIVED: 30 × $85,000]; at the
repository's fully loaded $200,000 a person
(`research/rocket_lab/neutron/launch_cost_economics.md` § 4.2) about $6M a
year [ESTIMATE]. The surge of about 70 people for one to two weeks costs about
$0.27M to $0.54M a launch at that loaded rate [DERIVED: 70 to 140
person-weeks × $200,000 / 52], a cost that rises with launches while campaigns
are rare and turns into a standing crew at high cadence.

### 3.5 What grows with launches and what does not

| Cost | Fixed or per launch | Evidence |
|---|---|---|
| Pads and site upkeep | fixed per pad and site; a pad added at an existing site adds little | Pad B shares Pad A's hangar, road and range control (RL, 2022) |
| Range | LC-1: Rocket Lab's own range control, a fixed cost; shared ranges (Wallops, Kodiak): fees per launch plus site support, amounts [UNKNOWN] | RL, 2022 |
| Standing site crews | fixed per site, about 30 at LC-2 in plan | Virginia Business, 2018 |
| Launch campaign crews | per launch where launches are rare (up to 100 for 1 to 2 weeks at LC-2); standing at high cadence | Virginia Business, 2018 |
| Licences | LC-2's FAA operator licence covers five years of launches; LC-1's consents permit up to 120 a year; per-mission approvals and their cost [UNKNOWN] | SpacePolicyOnline, 2020; PUG v6.5 |
| Third-party insurance | per launch; Electron's premium [UNKNOWN] (the repository sizes Neutron's at $1M to $2M a launch) | `research/rocket_lab/neutron/launch_cost_economics.md` § 4.1 |
| Factory overhead and depreciation | fixed up to the line's 52 a year, then a step (more lines, more real estate) | Q1 and Q3 2026 calls |
| Sustaining engineering, general and administrative | fixed, growing slowly | `research/rocket_lab/neutron/launch_cost_economics.md` § 4.1 |

### 3.6 Against the earlier analysis's $40M a year

The earlier analysis splits $4.9M a launch at 24 a year into about $1.7M of
fixed overhead ($40M a year) and $3.2M of hardware and direct labour, and
spreads the $40M to about $0.4M a launch at 100 a year and $0.1M to $0.2M at 200
to 400 (its section 3). Against the evidence [ESTIMATE]:

- **Today's pool: the same order.** The filings' line gives $14M to $24M of
  fixed cost inside cost of revenue; the nut reading gives about $110M with
  operating costs (a reading 05 § 1.2 retires). $40M sits inside that bracket. The order of magnitude, tens
  of millions of dollars a year, stands.
- **At scale the pool grows.** 200 to 400 a year needs about 4 to 8 pads across
  more licensed sites (§ 2.5), each with standing crews (about $6M a year loaded
  at LC-2's plan), upkeep and range costs, and a factory past its 52-a-year
  line. A pool of about $60M to $150M at 200 to 400 a year is more likely than
  $40M:

  | Pool a year | at 100 a year | at 200 a year | at 400 a year |
  |---|---|---|---|
  | $40M (the earlier analysis) | $0.40M | $0.20M | $0.10M |
  | $60M | $0.60M | $0.30M | $0.15M |
  | $100M | $1.00M | $0.50M | $0.25M |
  | $150M | $1.50M | $0.75M | $0.38M |

  [DERIVED: pool / launches.] At 200 to 400 a year the fixed share stays under
  $1M a launch in every row, so amortization works (A3 is not falsified), but it
  is likely $0.15M to $0.75M, not $0.1M to $0.2M; against a $1M to $1.5M cost
  target that difference matters.
- **The variable share looks larger.** The line's slope, $4.4M to $4.9M a
  launch, is above the analysis's $3.2M; it holds absorbed factory overhead and
  older, less-learned vehicles. Documents 01 and 02 own that number; it is noted
  here only.

## 4. Electron's payload by orbit

### 4.1 The published figures and the upgrades

In August 2020 Rocket Lab raised Electron's published payload from 150 kg to
200 kg for a 500 km SSO and from 225 kg to 300 kg for lower orbits; the gain
came from better batteries for the Rutherford engines' electric pumps, and it
also pays for the mass of recovery hardware on missions flown for recovery
([Space Connect, 2020-08-06](https://www.spaceconnectonline.com.au/launch/4469-rocket-lab-increases-payload-for-electron-rocket-to-enable-interplanetary-missions);
[WIKI Electron](https://en.wikipedia.org/wiki/Electron_(rocket));
[PUG v6.5](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873),
which words it as more performance released from the engines) [FACT]. The
repository's `research/rocket_lab/electron/electron_specs.md` § 3 carries the same pair (about 300 kg to LEO,
about 200 kg to a 500 km SSO) [consistent].

### 4.2 The reference orbits

- **200 kg:** a circular SSO at 500 km altitude, in the user's guide's words
  ([PUG v6.5](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873))
  [FACT with § 4.1]. No inclination is printed; a 500 km SSO lies near 97.4
  degrees (the study's reference). It is flown from LC-1, since LC-2 offers no
  SSO (§ 1.4).
- **300 kg:** to lower orbits, Rocket Lab's term, with no altitude or
  inclination in any source read [UNKNOWN as stated]. The guide's
  maximum-performance chart is for an elliptical orbit with a 180 km perigee
  at 39 degrees, launched due east from Mahia (its Figure 13 caption and text, [PUG v6.5](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873))
  [FACT-SS], so the 300 kg most likely sits at the low-apogee end of that chart:
  the most Electron lifts at all, not a customer's working orbit [ESTIMATE].

### 4.3 The performance curves

The guide (v6.5, August 2020) has a chart of performance to circular orbits
(Figure 12) and the elliptical chart above (Figure 13); in the HTML copy their
values are images, so no point of either curve was read [UNKNOWN]. The current
guide (v7.0, November 2022) is a PDF only, not fetched under the no-download
rule. The repository found the same gap: Electron publishes no fine-grained
altitude curve (`research/rocket_lab/neutron/neutron_payload_vs_orbit.md` § 3.4).

### 4.4 The orbit's share against the site's

From the measurement (§ 5) and Rocket Lab's two figures:

- **The site's share from Mahia is about nil.** SSO from LC-1 is a direct
  launch (a south-southwest azimuth near 190 degrees, inside the 39 to 120
  degree range), with no dogleg [DERIVED from § 1.4 and the measurement]. So
  the 300 to 200 kg drop is all the orbit's.
- **The orbit's share, split.** At Mahia a due-east launch gains 360.6 m/s
  from the Earth's spin, and a direct 97.4 degree SSO launch gives up 60 m/s;
  the speed the rocket must add at insertion rises by 428.8 m/s [DERIVED]. The
  higher orbit adds 91 m/s (from a 180 by 500 km ellipse) to 184 m/s (from a
  180 km circle) [DERIVED]. Total 520 to 612 m/s, so the spin is 70 to 82% of
  the drop and the altitude 18 to 30% [DERIVED]. The exchange ratio is 100 kg
  over that, 0.16 to 0.19 kg per m/s [ESTIMATE: payload is not linear in speed,
  and the 300 kg orbit's apogee is not published].
- **The spin's loss is the same from any pad.** For a direct launch into
  inclination i, the spin's share along the orbit is the equator's speed times
  cos i, whatever the latitude: −60 m/s for 97.4 degrees at every site in the
  table [DERIVED]. What a pad's latitude changes is the due-east gain, which
  sets the LEO figure, not the SSO one.
- **Where a site does cost.** From a site that cannot fly the direct SSO
  azimuth over open sea, a dogleg adds a loss of its own: Wallops' corridor
  stops at 60 degrees (§ 1.4), and the repository's estimate for Neutron's
  dogleg there is 5 to 15% of payload on top
  (`research/rocket_lab/neutron/sso_from_virginia_feasibility.md` § 3.2) [ESTIMATE there]; Electron's is
  [UNKNOWN]. The same applies below 39 degrees from Mahia.

### 4.5 What a pad at the best location gives Electron to SSO

**About 200 kg to a 500 km SSO, the same as Mahia today** [ESTIMATE, on the
measured physics]. Mahia is already a clean SSO site. A direct SSO launch from
Kodiak saves 4.3 m/s against Mahia, from Andøya 6.6 m/s: about 1 kg either way
[DERIVED: 4.3 to 6.6 m/s × 0.16 to 0.19 kg per m/s]. A high-latitude pad would
lose LEO payload instead: Kodiak's due-east gain is 109.7 m/s below Mahia's,
about 18 to 21 kg less to a low due-east orbit [DERIVED]. An equatorial pad
would add about 17 to 20 kg to that orbit and nothing to SSO [DERIVED]. So the
investor's "a new pad at the best location" buys cadence, schedule and orbits
outside today's corridors (and, for US government missions, a US site), not
SSO mass. A4 holds at about 200 kg to a 500 km SSO; the share the orbit takes
is fixed, and the best pad cannot remove it.

## 5. Measurement: the Earth's spin by latitude

`research/rocket_lab/electron/scale/measurements/earth_rotation_by_latitude_12_08.py`, run as
`PYTHONDONTWRITEBYTECODE=1 python3 -I <script>`, writes
`research/rocket_lab/electron/scale/measurements/earth_rotation_by_latitude_12_08.txt` beside it (standard library only;
WGS84 ellipsoid and spin rate).

Formulas (phi the geodetic latitude, i the inclination, beta the inertial
launch azimuth from north):

- surface speed: v(phi) = omega × a × cos(phi) / sqrt(1 − e² sin²(phi))
- due east: the launch gains v(phi)
- direct launch into inclination i: sin(beta) = cos(i) / cos(phi); the spin's
  share along it is v(phi) × cos(i) / cos(phi), negative for a retrograde orbit
- swing: the due-east gain less the SSO share
- check at insertion (500 km): the rocket must add |V − v| =
  sqrt(V² + v² − 2 V v sin(beta)), V the circular orbit speed; due east, V − v

| Site | Latitude | v(phi), m/s | SSO share, m/s | Swing, m/s | Insertion gap, m/s |
|---|---|---|---|---|---|
| Equator | 0 | 465.1 | −59.9 | 525.0 | 538.9 |
| Mahia, LC-1 | 39.262 S | 360.6 | −60.0 | 420.6 | 428.8 |
| Wallops, LC-2 | 37.834 N | 367.8 | −60.0 | 427.8 | 436.4 |
| Kodiak, PSCA | 57.435 N | 250.9 | −60.0 | 311.0 | 314.9 |
| SaxaVord | 60.818 N | 227.4 | −60.1 | 287.4 | 290.5 |
| Esrange | 67.894 N | 175.5 | −60.1 | 235.6 | 237.4 |
| Andøya, Pad A | 69.109 N | 166.3 | −60.1 | 226.4 | 228.0 |

The due-east share is v(phi) itself. The insertion gap is the swing plus a
small cross-track term (v² cos²(beta) / 2V, 2 to 14 m/s). Latitudes: Mahia and
Wallops from the user's guide, the others from Wikipedia (the .txt lists each).
The .txt also gives the altitude term (Hohmann 180 to 500 km, 183.5 m/s; 180 by
500 km ellipse circularized, 91.2 m/s), the exchange ratio and each site's
direct-SSO saving against Mahia (§ 4.4, § 4.5). Wallops' direct-SSO row is
physics only: its range allows 38 to 60 degrees.

## 6. Against the repository's research and the earlier analysis

- **The rotation loss in the repository is high.**
  `research/rocket_lab/neutron/neutron_payload_vs_orbit.md` § 2.2 and
  `research/rocket_lab/neutron/sso_from_virginia_feasibility.md` § 3.1 put the loss of the spin's assist for
  SSO from Wallops at about 0.5 to 0.8 km/s of extra speed. The measurement
  gives 0.43 to 0.44 km/s at Wallops for the spin alone; 0.5 to 0.8 holds only
  with the altitude raise (0.1 to 0.2 km/s) or a dogleg added. Their due-east
  gain at Wallops, 0.3 to 0.4 km/s, matches (0.368). The orbit primer's 0.4 km/s
  at the equator is close (0.465). The LEO-to-SSO bands (20 to 35% in the
  primer, about 33% for Electron in `research/rocket_lab/neutron/neutron_payload_vs_orbit.md` § 3.4) match
  Electron's 300 to 200 kg.
- **The repository's site list is out of date.** `research/rocket_lab/electron/electron_specs.md` § 5 (May
  2026) lists LC-1 and LC-2 only; LC-4 at Kodiak is now being built.
- **The earlier analysis's sites row** (LC-1A, LC-1B and LC-2, cited to
  Wikipedia) is right for flown pads and misses LC-4.
- **Its fixed overhead** ($40M a year) is the right order today, but treats
  the pool as flat; at 200 to 400 a year the fixed share is more likely $0.15M
  to $0.75M a launch than $0.1M to $0.2M (§ 3.6).
- **Its premise of pads "optimized for target inclinations such as SSO"**
  adds little payload: Mahia already flies SSO directly, and a high-latitude
  pad adds about 1 kg (§ 4.5).
- **Its price-per-kilogram table** divides by 300 kg to LEO and 200 kg to SSO.
  Both are Rocket Lab's figures, but the 300 kg is most likely a 180 km perigee
  maximum, not a working orbit [ESTIMATE]; a comparison with Transporter (an SSO rideshare) should use
  the 200 kg.

## Sources

Fetched, with the date each page carries:

- [Air & Space Forces Magazine, 2026-07-27: Space Force picks Rocket Lab for suborbital launches from Alaska](https://www.airandspaceforces.com/space-force-rocket-lab-suborbital-launches-alaska-spaceport/) (PRESS)
- [Stars and Stripes, 2026-07-28: Rocket Lab, Pentagon, Alaska launches](https://www.stripes.com/branches/space_force/2026-07-28/rocket-lab-pentagon-alaska-launches-22386077.html) (PRESS)
- [KMXT via Alaska Public Media, 2026-07-29: Rocket Lab to do missile defense testing at Kodiak](https://alaskapublic.org/news/2026-07-29/rocket-lab-to-do-missile-defense-testing-at-kodiak-island-spaceport) (PRESS quoting REG)
- [Defense One, 2026-08-05: Can an Alaskan spaceport ease the Pentagon's launch bottleneck?](https://www.defenseone.com/technology/2026/08/can-alaskan-spaceport-ease-pentagons-launch-bottleneck/415238/) (PRESS)
- [Exterra, 2026-08-18: Deployable launch system (GHOST)](https://www.exterrajsc.com/p/deployable-launch-system-aims-to) (PRESS quoting RL's 2026-08-10 release)
- [New Space Economy, 2026-10-29: Kodiak spaceport adds pads and upgrades payload processing](https://newspaceeconomy.ca/2026/10/29/kodiak-spaceport-adds-pads-and-upgrades-payload-processing/) (PRESS citing KMXT and REG)
- [Rocket Lab Q3 2026 earnings call, 2026-11-09 (Mitrade's transcript page, dated 2026-11-10)](https://www.mitrade.com/insights/news/live-news/article-8-2246127-20261110) (RL)
- [Rocket Lab Q1 2026 earnings call transcript, 2026-05 (Motley Fool)](https://www.fool.com/earnings/call-transcripts/2026/05/08/rocket-lab-rklb-q1-2026-earnings-transcript/) (RL)
- [Rocket Lab release on Pad B, 2022-02-23 (Space-Travel mirror)](https://space-travel.com/rocket-lab-officially-opens-third-launch-pad-next-launch-within-a-week-999/) (RL)
- [Electron Payload User's Guide v6.5, August 2020 (ReadKong HTML copy)](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873) (RL)
- [Space Connect, 2020-08-06: Rocket Lab increases payload for Electron](https://www.spaceconnectonline.com.au/launch/4469-rocket-lab-increases-payload-for-electron-rocket-to-enable-interplanetary-missions) (PRESS quoting RL)
- [Rocket Lab release on the 100th Electron launch, 2026-11-14 (Finviz)](https://finviz.com/news/422837/rocket-lab-hits-100-electron-launches-fastest-commercial-rocket-to-reach-the-milestone) (RL)
- [satnews, 2025-06-28: two launches in under 48 hours](https://satnews.com/2025/06/28/rocket-lab-launches-symphony-in-the-stars-and-makes-new-launch-record-of-two-launches-under-48-hours/) (PRESS quoting RL)
- [TechCrunch, 2024-11-25: two missions within 24 hours](https://techcrunch.com/2024/11/25/rocket-lab-nails-two-missions-within-24-hours-one-in-each-hemisphere) (PRESS)
- [TechCrunch, 2024-05-03: NASA expanding Wallops to three times as many launches](https://techcrunch.com/2024/05/03/nasa-is-expanding-its-wallops-island-facility-to-support-three-times-as-many-launches/) (PRESS quoting REG)
- [satnews, 2019-12-12: Rocket Lab opens Launch Complex 2](https://satnews.com/2019/12/12/rocket-lab-opens-their-launch-complex-2-in-the-u-s/) (PRESS quoting RL)
- [SpacePolicyOnline, 2020-09-01: FAA approves Rocket Lab's operator licence for Wallops](https://spacepolicyonline.com/news/faa-approves-rocket-labs-operator-license-for-wallops-launch-complex/) (PRESS)
- [Virginia Business, 2018-12-31: Wallops launch site will be company's first in U.S.](https://virginiabusiness.com/wallops-launch-site-will-be-companys-first-in-u-s/) (PRESS quoting RL)
- [Wairoa District Council, 2018-10-29: Mahia still number one for Rocket Lab launches](https://wairoadc.govt.nz/our-council/news/article/236/mahia-still-number-one-for-rocket-lab-launches) (REG)
- [Hawke's Bay Today, 2018-05-24: Mahia launch site to expand launch options](https://www.nzherald.co.nz/hawkes-bay-today/news/rocket-labs-hawkes-bay-launch-site-to-expand-launch-options/GS2FAM6NS52VWZVAEBGADR54WY) (PRESS)
- [Satellite Today, 2016-09-27: Rocket Lab completes its first orbital launch complex](https://www.satellitetoday.com/finance/2016/09/27/rocket-lab-completes-first-orbital-launch-complex/) (PRESS)
- [Orbital Radar: Mahia spaceport, updated 2026-12-08](https://orbitalradar.com/spaceports/mahia) (tracker)
- [Space Launch Schedule (European Spaceflight), 2026-10-01: Norway proposes paying for a second Andøya pad](https://www.spacelaunchschedule.com/space-news/norwegian-government-proposes-paying-for-second-andoya-launch-pad/) (PRESS)
- [Wikipedia: Rocket Lab Launch Complex 1, edited 2026-11-27](https://en.wikipedia.org/wiki/Mahia_LC-1A) (WIKI)
- [Wikipedia: Electron (rocket)](https://en.wikipedia.org/wiki/Electron_(rocket)) (WIKI)
- [Wikipedia: Pacific Spaceport Complex - Alaska](https://en.wikipedia.org/wiki/Pacific_Spaceport_Complex_%E2%80%93_Alaska) (WIKI)
- [Wikipedia: Andøya Space](https://en.wikipedia.org/wiki/And%C3%B8ya_Space) (WIKI)
- [Wikipedia: SaxaVord Spaceport](https://en.wikipedia.org/wiki/SaxaVord_Spaceport) (WIKI)
- [Wikipedia: Esrange](https://en.wikipedia.org/wiki/Esrange) (WIKI)

Refused or not fetched (named so later research need not retry blind):
[Advanced Television, 2026-11-02: Rocket Lab backing new Alaska launch pads](https://www.advanced-television.com/2026/11/02/rocket-lab-backing-new-alaska-launch-pads/) (403);
[Space.com: Rocket Lab to start launching missile-defense missions from Alaska](https://www.space.com/space-exploration/launches-spacecraft/rocket-lab-to-start-launching-missile-defense-missions-from-alaska-under-usd266-million-space-force-deal) (403);
[Rocket Lab: launch with us](https://rocketlabcorp.com/launch/launch-with-us/) (403);
[GeekWire, 2018: Rocket Lab picks Virginia's Wallops Island](https://www.geekwire.com/2018/rocket-lab-picks-virginias-wallops-island-u-s-launch-site-adding-n-z-pad/) (403);
[Space.com, 2019: Rocket Lab opens US launch site](https://www.space.com/rocket-lab-opens-us-launch-site-nasa-wallops.html) (403);
[ASD News, 2026-08-10: GHOST](https://asdnews.com/news/aerospace/2026/08/10/rocket-lab-unveils-ghost-deployable-launch-system-enable-responsive-space-missions-worldwide) (403);
[CompositesWorld: GHOST](https://www.compositesworld.com/news/ghost-deployable-launch-system-by-rocket-lab-to-enable-responsive-global-space-missions) (403);
[Rocket Lab release on VICTUS HAZE (investor site)](https://investors.rocketlabcorp.com/news-releases/news-release-details/rocket-lab-shatters-responsive-space-record-launches-us-space) (headline seen in search only);
[Electron Payload User Guide 7.0 (PDF)](https://rocketlabusa.com/assets/Electron-Payload-User-Guide-7.0-v6.pdf) (PDF, not fetched by rule).

The repository's research cited (read, not edited): `research/rocket_lab/electron/electron_specs.md`
§ 3 and § 5; `research/rocket_lab/neutron/sso_from_virginia_feasibility.md`
§ 2 and § 3; `research/rocket_lab/neutron/neutron_payload_vs_orbit.md` § 2 and
§ 3.4; `research/orbital/orbit_types_primer.md`, "Reaching LEO / SSO";
`research/rocket_lab/neutron/launch_cost_economics.md` § 4;
`research/valuation/rklb_baseline_financials.md` § 2, § 3b and § 6 (the
Launch Services figures and launch counts behind § 3.2).

## Open questions and uncertainties

1. **The same-pad turnaround.** The shortest interval flown from one pad is 6 d 21 h 17 min (about 53 a year; 08 § 2.2); the fastest from one site with two pads is
   37 h 40 min. A pad's own physical limit is
   unknown, so the 50 to 60 a pad a year rests on the licence.
2. **What sets LC-1's 120 a year,** and can it rise: the council's resource
   consent, New Zealand's launch licence or the FAA licence. The answer
   decides whether Mahia alone can pass 120 a year.
3. **Wallops' expansion.** Whether NASA issued the final assessment raising
   the site to 52 launches a year (projected for December 2025) was not found.
4. **Kodiak.** Whether the request for 36 launches a year is approved; whether
   and when LC-4 flies orbital Electron; Rocket Lab's own spend there; the first
   pad's actual completion (due January 2027).
5. **Pad costs.** LC-1's and LC-1B's costs are not disclosed; LC-2's $20M is a
   2018 plan. GHOST's cost is not disclosed.
6. **The 300 kg reference orbit and the curves.** The apogee behind 300 kg and
   any point of the guide's curves need the PDF guide or Rocket Lab; this moves
   the exchange ratio (0.16 to 0.19 kg per m/s), not the conclusion on SSO.
7. **The fixed pool.** Rocket Lab does not report it; the nut reading rests on
   one sentence; LC-1's staffing, range fees at Wallops and Kodiak, and
   Electron's insurance premium were not found. Document 01's filings work may
   tighten § 3.2.
8. **Doglegs for Electron.** The payload cost of steering below 39 degrees
   from Mahia, or of any SSO from a coastal site, is not published.
9. **The recovery penalty.** A recovery mass cost on recovery missions is
   reported (SpaceNews, seen in search results only) but not verified here.
10. **Status checks not run** (the 20-search cap was reached): RFA One's first
    SaxaVord launch, Esrange's cost and first launch date, PSCA's original
    construction cost, and the spaceport's six pads (KMXT) against Wikipedia's two
    pads plus LP-3B and LP-3C.

## Terms

- **LC-1 (Pads A and B), LC-2, LC-3, LC-4**: Rocket Lab's launch complexes:
  Mahia (Electron, two pads), Wallops (Electron), Wallops (Neutron), Kodiak
  (Electron and HASTE, two pads, being built).
- **PSCA**: the Pacific Spaceport Complex - Alaska on Kodiak Island, owned by
  the Alaska Aerospace Corporation (AAC), the state's spaceport company.
- **GHOST**: Global Hypersonic and Orbital Spaceport Technology, Rocket Lab's
  launch site packed in shipping containers for Electron and HASTE.
- **Wallops, MARS, Virginia Space**: NASA's Wallops Flight Facility; the
  Mid-Atlantic Regional Spaceport on it; the state body that runs that spaceport.
- **WISE EA**: NASA's Wallops Island Southern Expansion environmental
  assessment, proposing 52 launches a year.
- **Launch allowance**: the most launches a year a site's licence or
  environmental approval permits.
- **Resource consent**: a New Zealand local council's planning permission for
  an activity's effects.
- **Wairoa District Council**: the council for Mahia's district.
- **Andøya Spaceport, SaxaVord, Esrange**: high-latitude small-launch sites in
  Norway, Shetland (UK) and Sweden.
- **Isar Aerospace (Spectrum), Rocket Factory Augsburg (RFA One), Skyrora,
  Firefly (Alpha), Perigee (Blue Whale 1), Astra (Rocket 3), ABL (RS1)**: small
  launchers and their rockets at those sites.
- **Pad recycle time**: the time to ready a pad for its next launch.
- **Notice to launch**: a customer's order to fly; VICTUS HAZE measured its
  record from it.
- **Launch azimuth**: the compass heading a rocket flies at launch.
- **Direct launch**: a launch straight into the target orbit's plane, with no
  dogleg.
- **The swing**: the Earth's spin a due-east launch gains less what an SSO
  launch gives up.
- **Insertion gap**: the extra speed the rocket must add at orbit insertion for
  SSO over a due-east orbit at the same altitude.
- **Exchange ratio**: kilograms of payload per metre a second of speed.
- **Hohmann transfer**: the two-burn move between two circular orbits.
- **Cost of revenue, absorption**: the cost a company books against what it
  sold; absorption spreads fixed factory costs into each unit built.
- **The nut**: a business's fixed costs a year, the CFO's word.
- **Standing crew, campaign crew**: staff kept at a site year-round; staff
  added for one launch.
- **Range control**: the safety and tracking function a launch range provides;
  Rocket Lab runs its own at LC-1.
