# Topic 08: what 200 to 400 Electron launches a year take: licences, sites, factory and supply

Wave 2, document 08. Written 2026-12-08; status: reviewed (linted once; the sources behind the tables re-checked before the move (2026-12-08)). Every status below
is as of 2026-12-08 unless it carries its own date.

Corrected 2026-12-08, lint 2 fixes d9 and a18 (a): Wallops' other pad (2 missions a year, most likely LC-3) added to § 1.2; the $200,000 loaded cost cited; the debris cap's years in S2's labels (during 2034 at 120 a year, during 2044 at 52, by the end of 2071 at 20).


Tags: [FACT] two or more independent sources; [FACT-SS] one source;
[DERIVED] arithmetic shown; [ESTIMATE] a judgment, its basis stated;
[UNKNOWN] not found, never filled in. Source kinds: **RL** is Rocket Lab's own
word (a filing, an exhibit it filed, a release, an earnings call); **REG** a
regulator, government or site operator; **PRESS** a news report or a law
firm's note; **WIKI** Wikipedia. Two outlets quoting one release or one agency
count as one source. Numbers are carried only from page text a fetch returned;
a figure seen only in a search excerpt is named as such and kept out of the key
figures. Wave 1's documents are cited by path and section, never by line.

The measurement: `research/rocket_lab/electron/scale/measurements/cadence_requirements_12_08.py`, writing
`research/rocket_lab/electron/scale/measurements/cadence_requirements_12_08.txt` (run
`PYTHONDONTWRITEBYTECODE=1 python3 -I <script>`; 7 checks, 0 failed; a second
run writes the same bytes). Cited below as "the measurement", with its section.

## Summary

**Red flag check: none that changes the study's question or its bottom line.**
No hard limit holds Electron far below 200 a year. Every limit found is a
licence, a lease, a rule's running total or a factory step, each scoped to a
window and each with a route past it. But the licensed ceiling is lower than
wave 1 had, nearly all of it is one site (Mahia), and two limits are new to the
study: New Zealand's running total of 1,000 launches whose stages may fall in
its waters without a marine consent, and Mahia's lease, which ends in 2036 at
the latest.

1. **The licensed ceiling: at most 128 launches a year at Electron's sites
   today, 137 once LC-4 flies, 164 if Kodiak's 36 is approved [DERIVED].**
   LC-1 at Mahia is permitted up to 120 a year by its consents: Rocket Lab's
   lease deed records that it "holds all necessary statutory and regulatory
   consents that permit up to 120 launches per year". LC-2 at Wallops is
   "currently licensed to launch 8 missions per year" (FY2025 10-K), down from
   9 (FY2024 10-K) and the 12 planned in 2018. Kodiak's spaceport allows 9 a
   year site-wide, with 36 asked since at least February 2019 and not
   approved. So lint 1's 132, 141 and 168 become 128, 137 and 164, each an upper
   bound: Wallops' and Kodiak's allowances are shared with HASTE and other
   users. Mahia holds 94% of today's ceiling, and every orbital Electron of
   2026 (19 of 19 to 2026-11-27) flew from it. Confidence: high.
2. **How the ceiling could rise, and what a new licensed site takes.** No rule
   caps launches a year: the FAA's Part 450 sets no number (a licence rests on
   an environmental review covering "all planned licensed activities", § 450.47),
   and New Zealand's licences carry none that was found. The number lives in a
   site's consent or environmental assessment, and it rises only through a new
   or amended one. On the record, that takes days to years: Mahia's consent took
   7 days in 2015; Kodiak's request for 36 has waited more than 7 years; NASA's
   assessment to take Wallops from 18 to 52 a year, projected for December 2025,
   was not found by December 2026. A new pad inside a licensed site takes about
   6 months (LC-4's first pad, by its due date) to 2 years (LC-1B, flown)
   [FACT]. A new site or a raised allowance takes about 2 to 8 years
   [ESTIMATE, from these cases]. A site abroad also needs a treaty like the one
   that lets US technology fly from Mahia [ESTIMATE]. Kodiak's wait is [DERIVED]:
   February 2019 to October 2026. Two more limits, neither a wall. **New Zealand's debris
   rule** allows 1,000 launches in all (a running total since 2016, raised from
   100 in February 2026); at Mahia's 120 a year it would be reached during 2034,
   at 20 a year by the end of 2071 [DERIVED], and past it each launch needs a marine
   consent (NZD 180,000 to 630,000, up to 9 months). **Mahia's lease** ends on
   30 November 2036 if every renewal is taken. Confidence: high on the numbers,
   medium on the timelines.
3. **What 200 and 400 a year take** [DERIVED; the measurement § 3, § 6, § 7].
   - **Pads:** 4 for 200 and 7 to 8 for 400, at 50 to 60 a pad, against the 5
     Electron will have. The shortest same-pad interval flown, 6.9 days, gives 53
     a pad a year.
   - **Licences:** past the 137 ceiling, 63 and 263 more launches a year: 1 to 2
     new sites for 200 and 3 to 8 for 400, at 36 to 120 a site, if each new
     allowance is Electron's alone.
   - **Factory:** 4 and 8 lines, at the 52 a year one line was built for.
   - **Engines:** 2,000 and 4,000 Rutherfords a year, 8 and 17 times 2025's
     about 240.

   Confidence: medium.
4. **Each new site's cost** [ESTIMATE].
   - **To build:** about $10M to $20M for Rocket Lab's own kind of site. LC-2's
     complex was $20M with Virginia Space, and all of Rocket Lab's "launch site
     assets", after nearly ten years of Electron, are $26.9M gross on its books. A pad
     beside an existing one costs less: the class rose $3.2M in 2022, the year
     LC-1B opened. State-built sites run $22M to about $60M (document 03 § 2.4).
   - **To run:** $3M to $10M a year in standing crew and written-off capital,
     before range fees, upkeep and insurance, which are not published (Wallops'
     per-mission fee is redacted in the agreement Rocket Lab filed). The 1 to 2
     new sites of 200 a year add $3M to $20M a year; the 3 to 8 of 400 a year,
     $9M to $80M [DERIVED].
   - **Mahia's land:** a launch fee of NZD 55,000 plus GST, rising 2% a year
     (about NZD 67,000 in 2026), plus NZD 50,000 a year in rent.

   Confidence: medium on capital, low on running cost.
5. **The factory: built for 52 a year, building about 23** (lint 1, 1.26).
   Rocket Lab built about 17 Electrons in the nine months to 2026-09-30 (Q3
   2026 10-Q), a 22.7-a-year pace with about 6 in Q3, against 24 in 2025. The
   stated "1 every 8 work days" (32.5 a year) is not yet in the filings.
   - **Past 52:** Rocket Lab says it takes "more real estate and a bigger
     factory" (May 2026), and "There's no technological feat required to double,
     triple ... it's just duplicating an additional factory lines" (November
     2026). It keeps no back-up factory. No maximum cadence above 52 built and
     120 licensed was found.
   - **A second line:** its cost is not disclosed. The whole company's machinery
     was $24.8M gross at the end of 2021, its property $87.5M, when one line
     sized for 52 already stood; that puts a line in the tens of millions of
     dollars [ESTIMATE].

   Confidence: high on the counts, low on a line's cost.
6. **The supply chain shows no named wall at 1,000 to 4,000 Rutherfords a
   year** [ESTIMATE].
   - **Engines:** printed in-house in Long Beach, by laser powder bed fusion on
     EOS, Nikon SLM and Renishaw machines, with Carpenter powders; the primary
     parts print in about 24 hours. 4,000 a year needs about 15 to 100 printers,
     across a bracket of 1 to 7 machine-days an engine [DERIVED on an ESTIMATE];
     the machine count is unpublished.
   - **Composites:** at 400 a year, one Rosie cell's 12 hours a rocket fills 55%
     of a year's hours; the carbon fiber is at most 0.5% of world demand
     [DERIVED, an upper bound].
   - **Batteries and avionics:** both in-house (lithium-polymer batteries built
     in Auckland, avionics in Long Beach); the cell supplier is not public.
   - **Named risks:** sole or limited vendors, buffer stock on long-lead items,
     and "critical minerals".

   Confidence: medium-low; volumes and suppliers are unpublished.
7. **Lower priority** (§ 5). RFA One's first SaxaVord launch slipped to 2027.
   Kodiak has two pads by Wikipedia's count and six by its chief executive's.
   PSCA's construction cost was not found, and doglegs and the recovery mass
   stay unsettled.

## Key figures

| Item | Value | Basis | Source |
|---|---|---|---|
| LC-1 permitted rate | up to 120 launches a year, under consents the lease acknowledges | [FACT] (RL: lease deed; 10-Ks) | [Mahia lease deed, cl. 9.3](https://www.sec.gov/Archives/edgar/data/1819994/000119312521200567/d169841dex1014.htm); [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/rklb-20251231.htm); [FY2024 10-K](https://www.sec.gov/Archives/edgar/data/1819994/000162828025008724/rklb-20241231.htm) |
| LC-1's grant | a launch at most every 72 hours over 30 years; the councils approved the application 7 days after it was filed (October 2015) | [FACT-SS] (WIKI, citing Stuff 2015 and Space.com 2016) | [WIKI LC-1](https://en.wikipedia.org/wiki/Rocket_Lab_Launch_Complex_1) |
| LC-2 licensed rate | 8 missions a year (FY2025 10-K); 9 (FY2024 10-K); 12 planned (2018) | [FACT-SS] each (RL) | the two 10-Ks; document 03 § 1.2 |
| Wallops site-wide | 18 a year, 6 of them liquid-fuelled (the 2019 programmatic EIS); 52 proposed, its final assessment not found | [FACT-SS] (NASA via PRESS) | [TechCrunch, 2024-05-03](https://techcrunch.com/2024/05/03/nasa-is-expanding-its-wallops-island-facility-to-support-three-times-as-many-launches/) |
| Kodiak site-wide | 9 a year; 36 sought pending an assessment (February 2019), still asked, not approved (October 2026) | [FACT] (REG via PRESS, 2019 and 2026) | [Juneau Empire, 2019-02-27](https://www.juneauempire.com/news/number-of-rocket-launches-could-take-off-in-kodiak); [New Space Economy, 2026-10-29](https://newspaceeconomy.ca/2026/10/29/kodiak-spaceport-adds-pads-and-upgrades-payload-processing/) |
| The ceiling at Electron's sites | 128 today; 137 once LC-4 flies; 164 with Kodiak's 36; upper bounds (126 and 135 if Wallops' 6 binds LC-2) | [DERIVED] | the measurement § 1 |
| Part 450 | no launches-a-year limit; a licence needs an approved EA, EIS, categorical exclusion or written re-evaluation covering all planned licensed activities | [FACT-SS] (REG: the rule) | [14 CFR 450.47](https://www.law.cornell.edu/cfr/text/14/450.47); [14 CFR 450.31](https://www.law.cornell.edu/cfr/text/14/450.31) |
| New Zealand's debris rule | 1,000 launches in all since 2016 (100 until February 2026) may drop debris in the EEZ without a marine consent | [FACT] (REG; PRESS) | [DLA Piper, 2026-02-27](https://www.dlapiper.com/en-us/insights/publications/2026/02/beyond-our-limits-new-zealand-increases-its-space-launch-limit); [National, 2026-02-12](https://www.national.org.nz/news/20260212-hon-judith-collins-space-launch-limits-increased-to-support-growth); [RNZ, 2026-02-12](https://www.rnz.co.nz/news/national/586696/government-increases-new-zealand-space-launch-limit-to-1000) |
| A launch past the debris cap | a fully notified marine consent, NZD 180,000 to 630,000, up to 9 months | [FACT-SS] (PRESS) | [DLA Piper](https://www.dlapiper.com/en-us/insights/publications/2026/02/beyond-our-limits-new-zealand-increases-its-space-launch-limit) |
| The debris cap reached | during 2034 at 120 a year from New Zealand; during 2044 at 52; by the end of 2071 at 20 (the government: not before 2050) | [DERIVED]; about 100 counted by the end of 2026 [ESTIMATE] | the measurement § 4 |
| New Zealand's licences | a launch licence and a facility licence under the Outer Space and High-altitude Activities Act 2017; Mahia's facility licence (May 2019) for five years | [FACT-SS] (REG via PRESS) | [RMLA, 2019-05-02](https://www.rmla.org.nz/news/2019/05/02/nz-space-agency-grants-first-launch-and-facility-licences) |
| Mahia's lease | about 9.65 ha from 2015-12-02; renewals to 2036-11-30 at most | [FACT] (RL: deed; 10-K) | [lease deed](https://www.sec.gov/Archives/edgar/data/1819994/000119312521200567/d169841dex1014.htm); [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/rklb-20251231.htm) |
| Mahia's land costs | launch fee NZD 55,000 plus GST each successful lift-off, up 2% a lease year (about NZD 67,000 in 2026); at least NZD 100,000 a year in fees; rent NZD 50,000 a year | [FACT-SS] (RL exhibit); the 2026 fee [DERIVED] | [lease deed, cl. 1.5, 9.2, 9.8, 9.9](https://www.sec.gov/Archives/edgar/data/1819994/000119312521200567/d169841dex1014.htm); the measurement § 5 |
| Shortest same-pad interval flown | 6 d 21 h 17 min (LC-1B, 2026-09-19 to 2026-09-26): 53 a pad a year at that interval | [DERIVED] on [FACT-SS] (WIKI list) | [List of Electron launches](https://en.wikipedia.org/wiki/List_of_Electron_launches); the measurement § 2 |
| Shortest interval at one site | 37 h 40 min (LC-1, both pads, June 2025) | [DERIVED] | document 03 § 1.3; the measurement § 2 |
| LC-1 orbital launches | 17 in 2025; 19 in 2026 to 2026-11-27, every orbital Electron of 2026 | [FACT-SS] (WIKI list) | [List of Electron launches](https://en.wikipedia.org/wiki/List_of_Electron_launches) |
| Pads needed | 2 at 100 a year; 4 at 200; 7 to 8 at 400 (50 to 60 a pad); Electron will have 5 | [DERIVED] | the measurement § 3 |
| New licensed sites past 137 | 200 a year: 1 to 2; 400 a year: 3 to 8 (at 36 to 120 a site, each wholly Electron's) | [DERIVED] | the measurement § 3 |
| Launch site assets, gross | $9.6M (2021), $12.8M (2022), $14.2M (2023), $20.7M (2024), $25.3M (2025), $26.9M (2026-09-30) | [FACT-SS] (RL filings) | [FY2022 10-K R69](https://www.sec.gov/Archives/edgar/data/1819994/000095017023006499/R69.htm); [FY2024 10-K R74](https://www.sec.gov/Archives/edgar/data/1819994/000162828025008724/R74.htm); [Q3 2026 10-Q R58](https://www.sec.gov/Archives/edgar/data/1819994/000181999426000074/R58.htm) |
| LC-2's range agreement | with VCSFA, ten years (to 2028-09-28); range, safety, logistics and NASA support; the per-mission fee redacted | [FACT-SS] (RL exhibit) | [LC-2 agreement](https://www.sec.gov/Archives/edgar/data/1819994/000119312521200567/d169841dex1015.htm) |
| LC-4 at Kodiak | first pad due 2027-01, a second planned; $22M federal for the spaceport's upgrades; Rocket Lab's spend not disclosed; orbital Electron not announced | [FACT] | document 03 § 2.1; [Q3 2026 call](https://www.mitrade.com/insights/news/live-news/article-8-2246127-20261110) |
| Site crews | LC-1: more than 25 (December 2019), plus 15 for Pad B; LC-2: 30 planned (2018) | [FACT-SS] each | [Hawke's Bay Today, 2019-12-18](https://www.nzherald.co.nz/hawkes-bay-today/news/rocket-lab-expanding-its-mahia-complex-for-more-frequent-launches/FSM7EGIEKUXWVDSOYUYITQJ6FU); document 03 § 3.4 |
| A new site's running cost | $3M to $10M a year before range fees, upkeep and insurance | [ESTIMATE] | the measurement § 9 |
| Electrons built | about 14 (2024), 24 (2025), 17 (nine months to 2026-09-30); about 11 in H1 2026 | [FACT-SS] (RL filings) | [Q3 2026 10-Q](https://www.boardroomalpha.com/sec/rklb-10-q-2026-11-09-0001819994-26-000074); document 01, Key figures |
| The factory's pace | 22.7 a year (nine months 2026); stated 32.5 (1 every 8 work days); built for 52 (an Electron a week) | [DERIVED]; [FACT-SS] (RL) | the measurement § 6; [Q3 2026 call](https://www.mitrade.com/insights/news/live-news/article-8-2246127-20261110); [satnews, 2018-10-16](https://satnews.com/2018/10/16/new-production-facility-for-rocket-lab-in-new-zealand-has-been-unveiled/) |
| The Auckland complex | a 7,500 m^2 factory in 2018; now about 200,000 sq ft in four leased buildings (lease to 2028-04-30): batteries, composite tanks, fairings, structures, kick stages, final integration | [FACT-SS] each (RL) | [satnews, 2018](https://satnews.com/2018/10/16/new-production-facility-for-rocket-lab-in-new-zealand-has-been-unveiled/); [FY2024 10-K](https://www.sec.gov/Archives/edgar/data/1819994/000162828025008724/rklb-20241231.htm) |
| Long Beach | Rutherford and avionics production, three buildings; the headquarters lease to 2027-06-30 | [FACT-SS] (RL) | [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/rklb-20251231.htm) |
| Lines needed | 2, 4 and 8 at 100, 200 and 400 a year (52 a line) | [DERIVED] | the measurement § 6 |
| The whole company's property, 2021-12-31 | $87.5M gross; machinery and equipment $24.8M; buildings $25.1M | [FACT-SS] (RL) | [FY2022 10-K R69](https://www.sec.gov/Archives/edgar/data/1819994/000095017023006499/R69.htm) |
| Rutherfords a year | 1,000, 2,000, 4,000 at 100, 200, 400 a year; about 240 in 2025 | [DERIVED] (ten a rocket) | the measurement § 7 |
| Rutherford printing | laser powder bed fusion (DMLS); EOS, Nikon SLM and Renishaw machines; Carpenter powders; primary parts in about 24 hours; the machine count unpublished | [FACT] (makers, process); [UNKNOWN] (count) | [VoxelMatters, 2026-05-16](https://www.voxelmatters.com/rocket-lab-rolls-the-1000th-rutherford-engine-off-its-production-line/); [WIKI Rutherford](https://en.wikipedia.org/wiki/Rutherford_(rocket_engine)) |
| Printers for 4,000 engines | about 15 to 100 machines (1 to 7 machine-days an engine, 75% uptime) | [DERIVED] on [ESTIMATE] | the measurement § 7 |
| Rosie at 400 a year | 4,800 hours, 0.55 of one cell's year | [DERIVED] on [FACT] (12 hours a rocket) | `research/rocket_lab/manufacturing_capability_2026.md` § 1.2; the measurement § 8 |
| Carbon fiber at 400 a year | at most 600 t, 0.47% of 2024's world demand of 126,500 t | [DERIVED, an upper bound] | [Composites United](https://www.composites-united.com/en/composites-united-market-report-2024-published-overview-of-the-current-composites-market-environment/); document 02 § 3.1 |
| Batteries | lithium polymer; the first stage's supplies over 1 MW; the second stage flies three packs and drops two; built and tested in Auckland; the cell supplier not public | [FACT-SS]; [UNKNOWN] (supplier) | [WIKI Rutherford](https://en.wikipedia.org/wiki/Rutherford_(rocket_engine)); [WIKI Electron](https://en.wikipedia.org/wiki/Electron_(rocket)); [FY2024 10-K](https://www.sec.gov/Archives/edgar/data/1819994/000162828025008724/rklb-20241231.htm) |
| Third-party insurance | the premium not published; its cost "has been increasing" | [UNKNOWN]; [FACT-SS] (RL) | [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/rklb-20251231.htm) |

## 1. The licences

### 1.1 What sets LC-1's 120 a year, and whether it can rise

**The consents, as Rocket Lab's lease records them.** The Mahia lease deed
(an exhibit Rocket Lab filed in 2021) says the landlord "acknowledges that the
Lessee holds all necessary statutory and regulatory consents that permit up to
120 launches per year from the Launch Site" (cl. 9.3), and that the lessee
"holds the appropriate resource consent for this purpose" (cl. 14.2)
([lease deed](https://www.sec.gov/Archives/edgar/data/1819994/000119312521200567/d169841dex1014.htm))
[FACT-SS]. Rocket Lab's 10-Ks say the complex "is capable of supporting up to
120 launches per year" with two pads
([FY2024 10-K](https://www.sec.gov/Archives/edgar/data/1819994/000162828025008724/rklb-20241231.htm);
[FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/rklb-20251231.htm))
[FACT]. Wikipedia gives the grant's terms: "a maximum launch rate of once every
72 hours over a period of 30 years", and the Wairoa District Council and the
Hawke's Bay Regional Council approved the application "only seven days after
its submission", by mid-October 2015, citing Stuff (2015) and Space.com (2016)
([WIKI LC-1](https://en.wikipedia.org/wiki/Rocket_Lab_Launch_Complex_1))
[FACT-SS]. So the 120 is a condition of the 2015 consents, granted under New
Zealand's Resource Management Act before the national space law existed
[ESTIMATE: the deed names "consents" without quoting them; the consent's own
text was not found].

**The other instruments carry no yearly number that was found.**

- **New Zealand's launch regime.** The Outer Space and High-altitude
  Activities Act 2017 requires a launch licence for the vehicle and a separate
  facility licence for the site. The first were granted to Rocket Lab in May
  2019, the facility licence "for the next five years"
  ([RMLA, 2019](https://www.rmla.org.nz/news/2019/05/02/nz-space-agency-grants-first-launch-and-facility-licences))
  [FACT-SS]. No launch count in either was found [UNKNOWN]. The agency's
  application page returned no text to the fetch.
- **The FAA.** A US company launching abroad is also FAA-licensed. Rocket Lab
  had flown under "launch licences from the US Federal Aviation
  Administration" before New Zealand's (RMLA). Part 450 sets no yearly number
  (§ 1.4).
- **The treaty.** LC-1 "is supported by a bi-lateral treaty between the United
  States and New Zealand governments" that lets US technology launch there,
  which "otherwise would not be permitted for launches from foreign soil"
  ([FY2024 10-K](https://www.sec.gov/Archives/edgar/data/1819994/000162828025008724/rklb-20241231.htm))
  [FACT-SS]. It is an enabler, not a count.

**A third limit binds by the 2030s at high cadence: New Zealand's debris
rule.** Under its exclusive economic zone regulations, "since 2016, up to 100
launches could deposit debris in the EEZ without requiring a marine consent". In
February 2026 the government raised "the permitted number of launches from 100
to 1,000". The old cap "was expected to be reached this year", and each launch
past it "would have required a fully notified marine consent costing
NZD180,000 - NZD630,000", "taking up to 9 months"
([DLA Piper, 2026-02-27](https://www.dlapiper.com/en-us/insights/publications/2026/02/beyond-our-limits-new-zealand-increases-its-space-launch-limit);
[National, 2026-02-12](https://www.national.org.nz/news/20260212-hon-judith-collins-space-launch-limits-increased-to-support-growth);
[RNZ, 2026-02-12](https://www.rnz.co.nz/news/national/586696/government-increases-new-zealand-space-launch-limit-to-1000))
[FACT: the 1,000; FACT-SS: the consent's cost]. It is a running total, not a
yearly rate: the minister's release says "the new limit will not be reached
until at least 2050", and RNZ's body text calls it a "total", though one of its
headlines says "per year" [FACT, by the sources' own words]. At 120 a year from
Mahia it would be reached during 2034, at 52 a year during 2044, at today's 20
by the end of 2071 [DERIVED, the measurement § 4; about 100 counted by the end of 2026
is an ESTIMATE]. Past it, each launch costs a consent (on the order of
$0.1M to $0.4M at 0.6 US dollars to the New Zealand dollar [ESTIMATE, the rate
not sourced here]) unless the cap is raised again, as it was in about a year
this time.

**The lease.** The deed's first term began on 2 December 2015, with six rights
of renewal of three years each; "if all rights of renewal are exercised", the
final expiry is "30 November 2036"
([lease deed, cl. 1.3, 1.4](https://www.sec.gov/Archives/edgar/data/1819994/000119312521200567/d169841dex1014.htm))
[FACT-SS]. The FY2025 10-K says the current term ends on 30 November 2027 and
the renewals allow use "through at least 2036"
([FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/rklb-20251231.htm))
[FACT]. Past 2036 Mahia is a negotiation [UNKNOWN]. The deed also gives an
option on further land (Blocks 2 and 3, cl. 3.2(a)) [FACT-SS].

**Can the 120 rise?** Yes, by a change to the consent, with the debris total
and the lease beside it [ESTIMATE]. Nothing found fixes the number in law: the
120 is a consent condition, and the 2015 consent took 7 days. The time and cost
of a variation for more launches were not found [UNKNOWN]. The landlord gains a
fee on every launch (§ 2.3), and the lessee holds option land. The second pad
needed no new land, buildings or (as far as the record shows) consent: "Pad B
will be built within the existing area leased by Rocket Lab ... with no
additional land required or new buildings to be built"
([Hawke's Bay Today, 2019-12-18](https://www.nzherald.co.nz/hawkes-bay-today/news/rocket-lab-expanding-its-mahia-complex-for-more-frequent-launches/FSM7EGIEKUXWVDSOYUYITQJ6FU))
[FACT-SS].

### 1.2 Wallops: LC-2's licence and the site's expansion to 52

**LC-2 is licensed for 8 missions a year, not 12.** Rocket Lab's FY2025 10-K
(filed 2026-02-26) says LC-2 "is currently licensed to launch 8 missions per
year"
([FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/rklb-20251231.htm)).
The FY2024 10-K said 9
([FY2024 10-K](https://www.sec.gov/Archives/edgar/data/1819994/000162828025008724/rklb-20241231.htm))
[FACT-SS each]. The 12 that wave 1 carried was Rocket Lab's 2018 plan of one
a month, repeated in the 2020 user's guide (document 03 § 1.2). Why the licence
fell from 9 to 8 is not stated [UNKNOWN]. LC-2's eight are "missions", HASTE
included. HASTE flies from Virginia, and no orbital Electron flew from LC-2 in
2026 (§ 2.2). So the US allowance serves HASTE first. The same 10-K licenses Rocket Lab's other Wallops pad for 2 missions a year "with the potential for an increased number of missions" (05 § 6); most likely LC-3, Neutron's [ESTIMATE], outside Electron's ceiling.

**The site-wide limit.** NASA's 2019 programmatic EIS authorizes 18 launches a
year at Wallops, "only six can involve liquid-fueled rockets, with the other 12
being solid-propellant rockets". The expansion assessment would "authorize 52
launches per year", with up to four new pads and methalox, "with the final
document published in December 2025"
([TechCrunch, 2024-05-03](https://techcrunch.com/2024/05/03/nasa-is-expanding-its-wallops-island-facility-to-support-three-times-as-many-launches/))
[FACT-SS: NASA via the press]. Three searches (one extended) and a fetch of
NASA's Wallops environmental page found no final assessment or finding of no
significant impact by 2026-12-08 [UNKNOWN]. The NASA page that turned up
(scoping in January to February 2024, a draft out for comment in January to
February 2026, the final EA in September 2026) was the shoreline project, not
the launch expansion
([NASA, shoreline EA](https://www.nasa.gov/goddard/memd/nepa/shoreline/))
[FACT-SS]. A search excerpt (not fetched) quotes an analysis that cites NASA's
Inspector General as expecting the assessment in December 2026; it is named
here only as a lead (open question 3).

**Does Wallops' 6 hold LC-2 below its licence?** The filing settles the
number that counts: Rocket Lab reports LC-2 licensed for 8 a year, more than
the 6 the press read into the 2019 document. Either the 6 does not count
Electron and HASTE as the press read it, or the counting differs (suborbital
HASTE apart from orbital, for one) [ESTIMATE]. The sources cannot say which. If
the 6 did bind, the ceiling would fall by 2, to 126 today and 135 once LC-4
flies (the measurement § 1). The study's point holds either way: Wallops adds
single digits.

### 1.3 Kodiak: the request for 36, and LC-4

- **The allowance.** In February 2019 the spaceport's operator, the Alaska
  Aerospace Corporation, held an FAA approval "to launch up to nine
  medium-sized rockets per year". "Pending an environmental assessment", it
  "could be the site of up to 36 smaller rocket launches per year"
  ([Juneau Empire, 2019-02-27](https://www.juneauempire.com/news/number-of-rocket-launches-could-take-off-in-kodiak))
  [FACT-SS]. In October 2026 the spaceport still allowed 9 a year and had
  asked for 36
  ([New Space Economy, 2026-10-29](https://newspaceeconomy.ca/2026/10/29/kodiak-spaceport-adds-pads-and-upgrades-payload-processing/),
  citing KMXT) [FACT-SS]. So the request has been open for more than seven
  years [DERIVED: February 2019 to October 2026]. Completing a pad does not
  change the allowance (document 03 § 2.1).
- **LC-4.** The first pad is under construction and due in January 2027, and
  a second is planned (document 03 § 2.1). On the Q3 2026 call (2026-11-09)
  the chief executive said "There's 2 pads side by side" and "we remain on track
  for 2027 launch out of those pads and multiple thereof"
  ([Q3 2026 call](https://www.mitrade.com/insights/news/live-news/article-8-2246127-20261110))
  [FACT-SS].
- **Orbital Electron and Rocket Lab's spend.** The first missions are HASTE,
  under the $266M Space Force contract. Orbital Electron from Kodiak is
  described as possible, not announced [FACT, document 03 § 2.1; nothing newer
  found]. Rocket Lab's own spend there is not disclosed [UNKNOWN]. The
  spaceport's upgrades run on about $22M of federal money, to refurbish one
  existing pad and build another (New Space Economy) [FACT-SS]. A November
  2026 headline, "Rocket Lab backing new Alaska launch pads"
  ([Advanced Television, 2026-11-02](https://www.advanced-television.com/2026/11/02/rocket-lab-backing-new-alaska-launch-pads/),
  a search result; the site refuses fetches), was not read.

### 1.4 How Part 450 and New Zealand's regime limit launches a year

- **The FAA's Part 450 sets no yearly number.** A vehicle operator licence
  needs a policy approval, a payload determination, a safety approval, the
  environmental review of § 450.47, and the information "to conduct a maximum
  probable loss analysis"
  ([14 CFR 450.31](https://www.law.cornell.edu/cfr/text/14/450.31)). Under
  § 450.47 the FAA complies with the National Environmental Policy Act
  "prior to issuing a launch or reentry license". The application "must include
  an approved FAA Environmental Assessment, Environmental Impact Statement,
  categorical exclusion determination, or written re-evaluation", covering "all
  planned licensed activities". When directed, the applicant prepares the
  assessment or pays "an FAA-selected and -managed consultant contractor" for an
  EIS ([14 CFR 450.47](https://www.law.cornell.edu/cfr/text/14/450.47))
  [FACT-SS: the rule]. Neither section mentions launches a year. So the number
  in practice is the number the environmental document analyzed: Kodiak's 9 is
  its FAA approval (§ 1.3), and Wallops' 18 is NASA's 2019 EIS (§ 1.2).
  Raising it means a new or supplemental review [DERIVED from the rule's text].
- **New Zealand's regime counts launches by permit and by debris, not by
  year.** It needs a launch licence, a facility licence, and a payload permit
  for each payload (the agency's permit decisions are published one by one;
  search results). The yearly 120 sits in the council consent (§ 1.1). The
  regime's one count is the EEZ debris rule's running total of 1,000 (§ 1.1)
  [FACT for the structure; UNKNOWN whether a licence carries a count].

### 1.5 What a new licensed site takes, in time and cost

The cases on record [FACT each; dates from document 03 § 1.1, § 2.1 and the
sources above]:

| Case | What it took |
|---|---|
| LC-1, Mahia (a new private site) | consents in 7 days (October 2015); lease from 2015-12-02; ground broken 2015-12; first launch 2017-05-25: about 19 months from consent to flight |
| LC-2, Wallops (a pad at a federal range) | chosen 2018; built February to December 2019 for $20M with Virginia Space; FAA operator licence 2020; first launch 2023-01-24, held back by NASA's autonomous flight termination system: more than 4 years |
| LC-1B (a pad beside a licensed one) | announced 2019-12-19; first launch 2022-02-28: about 2 years, inside the existing lease |
| LC-4's first pad (a pad at a licensed spaceport) | contract July 2026; pad due January 2027: about 6 months, under Kodiak's existing 9 a year |
| Kodiak's allowance, 9 to 36 | sought pending an assessment by February 2019; not approved by October 2026: more than 7 years so far |
| Wallops' allowance, 18 to 52 | announced May 2024, final projected December 2025; not found by December 2026 |
| New Zealand's debris total, 100 to 1,000 | raised in February 2026 as the old total neared |

**Reading** [ESTIMATE]. Building a pad is fast and cheap: months to 2 years,
and single-digit to tens of millions of dollars (§ 2.1). The licence is the long
pole. A new or raised allowance takes about 2 to 8 years, set by the
environmental review, and its cost is the applicant's (an EA, or an EIS by an
FAA-selected contractor). A review's cost was not found [UNKNOWN]. A site
outside the US and New Zealand would also need a treaty like the one behind
LC-1 before US-built Electron could fly from it, which GHOST's pitch to allied
nations implies but no source spells out [ESTIMATE].

### 1.6 The ceiling, and how it could rise

| | LC-1 | LC-2 | Kodiak (shared) | Sum |
|---|---|---|---|---|
| Today | 120 | 8 | (not yet flying) | 128 |
| Once LC-4 flies | 120 | 8 | 9 | 137 |
| If Kodiak's 36 is approved | 120 | 8 | 36 | 164 |
| Lint 1's sums | 120 | 12 | 9 or 36 | 132, 141, 168 |

[DERIVED, the measurement § 1; each an upper bound, since LC-2's and Kodiak's
allowances also carry HASTE and, at Kodiak, other users.] Routes past it:

1. Mahia's consent, raised by a variation, with pads on the option land. This
   is the biggest lever, since Mahia is 94% of today's ceiling.
2. Kodiak's 36, pending since 2019.
3. Wallops' 52, pending since 2024.
4. New sites, each a new review, and abroad a treaty.

At 200 a year Electron needs 63 launches a year past 137. At 400 a year it
needs 263: about 3 Mahia-sized allowances, or 6 to 8 at Wallops' or Kodiak's
proposed sizes (the measurement § 3) [DERIVED].

## 2. The sites and the pool at scale

### 2.1 What the sites cost

| Site | Cost | Basis | Source |
|---|---|---|---|
| LC-1 (Pad A, hangar, range control) | not disclosed | [UNKNOWN] | document 03 § 2.4 |
| LC-1B (a pad beside Pad A) | not disclosed; built "within the existing area leased", with "no additional land required or new buildings" | [UNKNOWN]; [FACT-SS] | [Hawke's Bay Today, 2019](https://www.nzherald.co.nz/hawkes-bay-today/news/rocket-lab-expanding-its-mahia-complex-for-more-frequent-launches/FSM7EGIEKUXWVDSOYUYITQJ6FU) |
| LC-2 (a whole site at Wallops) | $20M with Virginia Space, a $5M state grant (2018 plan) | [FACT-SS] | document 03 § 2.4 |
| All of Rocket Lab's "launch site assets" | $9.6M gross at 2021-12-31; $12.8M (2022); $14.2M (2023); $20.7M (2024); $25.3M (2025); $26.9M at 2026-09-30 | [FACT-SS] (RL filings) | [FY2022 10-K R69](https://www.sec.gov/Archives/edgar/data/1819994/000095017023006499/R69.htm); [FY2024 10-K R74](https://www.sec.gov/Archives/edgar/data/1819994/000162828025008724/R74.htm); [Q3 2026 10-Q R58](https://www.sec.gov/Archives/edgar/data/1819994/000181999426000074/R58.htm) |
| LC-4 at Kodiak | about $22M federal for the spaceport's upgrades (one pad refurbished, another built); Rocket Lab's spend not disclosed | [FACT-SS]; [UNKNOWN] | document 03 § 2.1 |
| GHOST (the containerized site) | not disclosed | [UNKNOWN] | document 03 § 2.4 |
| State-built analogues | Kodiak's 2014 repairs $26M to $29M; Andøya's second pad about NOK 650M (about EUR 60M); SaxaVord GBP 23.5M of grants and $137M of private debt | [FACT-SS] each | document 03 § 2.4 |

**What the books say** [DERIVED; ESTIMATE where marked]. After nearly ten years
of Electron, three Electron pads and two complexes, Rocket Lab carries $26.9M
gross of "launch site assets". What the class holds is not stated (document
01, Open questions), and site buildings may sit in "buildings and
improvements". The class rose $3.2M in 2022, the year LC-1B opened, which
brackets what a pad beside an existing one adds on Rocket Lab's books, if LC-1B
was not already in construction in progress at the end of 2021 [ESTIMATE].
LC-2's $20M was shared with Virginia Space, and the pad sits on the state's
spaceport, so most of it is not on Rocket Lab's books [ESTIMATE]. The investor's
"If you do another pad, it's insignificant" holds for the capital: a pad is a
few million dollars to Rocket Lab, a whole site of its own kind about $10M to
$20M, and a state-built site $22M to $60M (document 03 § 2.4) [ESTIMATE].
Spread over 50 launches a year for 10 years, $20M is $40,000 a launch (document
03 § 2.4).

### 2.2 The same-pad turnaround

**No pad recycle time is published, but the launch log shows the shortest
same-pad interval flown: 6 days 21 hours 17 minutes**, LC-1B, from 2026-09-19
03:22 to 2026-09-26 00:39 UTC. That is about 53 launches a pad a year if
repeated all year [DERIVED; the measurement § 2, from Wikipedia's list of the
2025 and 2026 orbital launches by pad
([List of Electron launches](https://en.wikipedia.org/wiki/List_of_Electron_launches))
[FACT-SS]]. Pad A's shortest is 7.6 days (January 2026). The median same-pad
interval in 2025 and 2026 is about 37 to 38 days. The shortest at one site, using both
pads, is 37 h 40 min (June 2025; document 03 § 1.3). The "15 hours 42 minutes"
the chief executive cited on the Q3 call ("we can turn the launch as people have
seen") is VICTUS HAZE's time from the Space Force's notice to launch (document
03 § 1.3), not a pad turnaround. So lint 1's 50 to 60 a pad stands. The flown
interval sits inside it, and a pad's physical limit is still [UNKNOWN].

The log also shows where orbital Electron flies: 17 orbital launches from LC-1
in 2025 and one from LC-2 (December 2025); 19 in 2026 to 2026-11-27, all from
LC-1 [FACT-SS, the same list]. HASTE flights sit in a separate table and are not
counted here.

### 2.3 Range fees, staffing and insurance

- **Wallops' range fee is redacted.** Rocket Lab's LC-2 agreement with the
  Virginia Commercial Space Flight Authority provides "all services incidental
  to VCSFA's operations at LC-2": maintenance of the facilities, launch
  support, logistics, "range instrumentation and safety", and "procuring and
  coordinating all NASA support required for each Electron Mission". It is
  paid as a "Launch Support Fee per Electron Mission" on milestones. The fee
  amounts, the price of launch support and the minimum liability insurance are
  redacted. The agreement runs ten years and does not oblige Rocket Lab to fly
  ([LC-2 agreement](https://www.sec.gov/Archives/edgar/data/1819994/000119312521200567/d169841dex1015.htm))
  [FACT-SS; the amounts UNKNOWN]. The 10-K gives its expiry as 2028-09-28.
- **Kodiak's fee is not published.** The spaceport has used no state or
  federal funds for its operations or maintenance since 2015 and "must instead
  rely on its earned revenue", from launches and from range services and
  rehearsals; it "has enough staff to support two missions or launches
  simultaneously"
  ([Alaska Public, 2024-10-11](https://alaskapublic.org/news/2024-10-11/kodiak-spaceport-relies-on-more-than-rocket-launches-to-generate-revenue))
  [FACT-SS]. No fee a launch was found [UNKNOWN]. It has supported 34 launches
  since 1998, to January 2026
  ([WIKI PSCA](https://en.wikipedia.org/wiki/Pacific_Spaceport_Complex_%E2%80%93_Alaska))
  [FACT-SS], about one a year.
- **Mahia's land fee is published.** The lease charges a "Launch Fee" of
  "$55,000 plus GST" for "every such successful rocket lift off", "increased by
  2% every Lease Year". If less than "$100,000 plus GST" is paid in a lease
  year, a minimum applies (cl. 9.9). Rent is "$50,000.00 plus GST per annum",
  CPI-adjusted by at most 2% a year
  ([lease deed](https://www.sec.gov/Archives/edgar/data/1819994/000119312521200567/d169841dex1014.htm))
  [FACT-SS; New Zealand dollars, as a New Zealand deed between New Zealand
  parties, ESTIMATE]. In the lease year to 2026-12-01 the fee is about NZD
  67,000 a launch [DERIVED: 55,000 x 1.02^10]. That is NZD 1.3M a year at 2026's
  19 launches and NZD 8.0M at 120 (the measurement § 5), about $40,000 a launch
  at 0.6 US dollars to the New Zealand dollar [ESTIMATE, the rate not sourced
  here]: a per-launch cost, under 1% of today's $4.9M. LC-1 runs its own range
  control, so it pays no range fee (document 03 § 3.1).
- **LC-1's staffing.** "More than 25 people are already employed at Launch
  Complex 1", and the second pad was to add 15 jobs
  ([Hawke's Bay Today, 2019-12-18](https://www.nzherald.co.nz/hawkes-bay-today/news/rocket-lab-expanding-its-mahia-complex-for-more-frequent-launches/FSM7EGIEKUXWVDSOYUYITQJ6FU))
  [FACT-SS], about 40 with two pads [DERIVED]. LC-2's plan was 30 standing jobs
  (document 03 § 3.4). Today's numbers were not found [UNKNOWN].
- **Electron's insurance premium is not published** [UNKNOWN]. The 10-K: "We
  have historically insured against liability to third parties from launch
  activities as required, by law", the coverage "may not be sufficient", and
  "The cost of our insurance has been increasing and may continue to increase"
  ([FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/rklb-20251231.htm))
  [FACT-SS]. The FAA sets the coverage licence by licence from a maximum
  probable loss analysis (§ 450.31(a)(6)). Electron's figure was not found, and
  the repository's $1M to $2M a launch is Neutron's
  (`research/rocket_lab/neutron/launch_cost_economics.md` § 4.1), not carried
  across.

### 2.4 What each new site adds to the fixed pool a year

[ESTIMATE, the measurement § 9; the pool itself, $60M to $150M a year at 200
to 400 a year, is document 03 § 3.6's and not re-estimated here.]

| Line | A new site a year | Basis |
|---|---|---|
| Standing crew | $2.6M (30 at $85,000) to $8.0M (40 at a loaded $200,000: `research/rocket_lab/neutron/launch_cost_economics.md` § 4.2; 03 § 3.4) | LC-2's plan; LC-1's 2019 count plus Pad B |
| Site capital written off | $0.5M ($10M over 20 years) to $2.0M ($20M over 10 years) | § 2.1 |
| Range fees and support at a shared range | per mission, amounts redacted or unpublished | [UNKNOWN] |
| Upkeep, utilities, insurance | not published | [UNKNOWN] |
| **A site, before the unknowns** | **$3M to $10M** | [DERIVED] |
| A pad added at an existing site | about $1.3M to $3.0M in crew (15 jobs) | LC-1B's 15 |

So the 1 to 2 new sites of 200 a year add about $3M to $20M a year, and the 3
to 8 of 400 a year about $9M to $80M, before range fees, upkeep and insurance
[DERIVED: $3M to $10M a site, times the count of § 1.6]. Against document 03
§ 3.6's pool, sites are the smaller part; the factory step past 52 is the
larger (§ 3). A new site's fixed cost is $0.06M to $0.28M a launch at 36 to 52
launches a year ($3M over 52 to $10M over 36), and less at Mahia-like rates
[DERIVED].

## 3. The factory

### 3.1 The line, and its real rate

- **The design rate.** The Auckland factory, opened on 12 October 2018, is "the
  new 7,500 sq/m (80,700 sq/ft) rocket development and production facility". It
  "enables the company to build an Electron rocket every week", "to support
  monthly launches in 2019, scaling to weekly launches by the end of 2020"
  ([satnews, 2018-10-16](https://satnews.com/2018/10/16/new-production-facility-for-rocket-lab-in-new-zealand-has-been-unveiled/))
  [FACT-SS]. Wikipedia carries the company's "more than 50 rockets per year"
  ([WIKI Electron](https://en.wikipedia.org/wiki/Electron_(rocket))). The chief
  executive's "built for 52 a year" is the same line (document 03 § 2.5)
  [FACT].
- **The real rate (lint 1, 1.26).** The Q3 2026 10-Q: "We built approximately
  14 Electron launch vehicles in 2024 and approximately 24 Electron launch
  vehicles in 2025", and "We built approximately 17 Electron launch vehicles
  during the nine months ended September 30, 2026". In the same nine months
  "We launched 18 Electron vehicles"
  ([Q3 2026 10-Q](https://www.boardroomalpha.com/sec/rklb-10-q-2026-11-09-0001819994-26-000074))
  [FACT-SS: RL]. Nine months at 17 is a 22.7-a-year pace. With about 11 in H1
  (the Q2 10-Q, document 01 Key figures), Q3 built about 6, a 24-a-year pace
  [DERIVED, the measurement § 6].
- **The stated pace.** "We're rolling a rocket off the production floor now at
  an average of 1 every 8 work days" (Q3 2026 call) is 32.5 a year, and February
  2026's "every 11 to 13 days" is 28 to 33 (document 02 § 2.2) [DERIVED]. To
  match it, Q4 2026 would need about 8 built, for about 25 in 2026 [DERIVED].
  The FY2026 10-K (about February 2027) settles it. The filings' figure stands
  until then.
- **The line's use.** It ran at about 46% of 52 in 2025 and 44% in 2026's nine
  months [DERIVED].

### 3.2 Rocket Lab on Electron past 52 a year, and any maximum

- **May 2026 (Q1 call):** the factory was built for 52 a year, the pads are no
  constraint at that rate, and going past 52 "needs more real estate and a bigger
  factory" (document 03 § 2.5, from the transcript) [FACT-SS].
- **November 2026 (Q3 call).** Asked by Citigroup's analyst to "revisit the
  multiyear outlook for Electron launches", the chief executive answered: "the
  big unlock for huge cadence, of course, is reusability"; "next year will be a
  big year for Electron"; "with the likes of other providers of rideshare going
  away, then the next logical alternative is, of course, an Electron"; "There's
  no technological feat required to double, triple whatever that ... at this
  point, it's just duplicating an additional factory lines and that kind of
  thing"; "we have multiple pads around the world, so we're well endowed in that
  side of it"; and "there's not too many limiters on Electron and there hasn't
  been ever really, it's how fast the market will grow". The CFO: "I believe our
  production teams will be able to deliver the vehicles next year to grow even
  faster than this year"
  ([Q3 2026 call](https://www.mitrade.com/insights/news/live-news/article-8-2246127-20261110))
  [FACT-SS].
- **The 10-K's caution:** "We do not maintain back-up manufacturing facilities
  or operations", and "Our manufacturing facilities are also subject to risks
  associated with an aging infrastructure"
  ([FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/rklb-20251231.htm))
  [FACT-SS].
- **A maximum cadence named:** none above the factory's 52 and LC-1's 120 (and
  the "more than 130 launch opportunities" of 2019 to 2020, document 03 § 1.2)
  [FACT: none found].

### 3.3 The factories, and what a second line would cost

- **Auckland** (Electron's line): "four adjacent leased buildings comprising an
  approximately 200,000 square foot" complex, whose manufacturing includes "the
  manufacture, assembly, and testing of high-voltage battery systems that power
  the Rutherford engines for Electron, the manufacturing and assembly of
  composite tanks, fairings, and other launch vehicle structures, electrical
  harnesses, complete kick stages, and final vehicle integration". Its primary
  lease ends on 2028-04-30
  ([FY2024 10-K](https://www.sec.gov/Archives/edgar/data/1819994/000162828025008724/rklb-20241231.htm);
  the FY2025 10-K repeats it) [FACT-SS].
- **Long Beach** (engines and avionics): "Our Rutherford engine and avionics
  production activities are conducted out of our Long Beach facilities", three
  buildings, beside Neutron's Archimedes and the spacecraft lines; the
  headquarters lease ends on 2027-06-30
  ([FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/rklb-20251231.htm))
  [FACT-SS].
- **Engine testing:** Rocket Lab leases the Rutherford, Stack and Curie test
  sites at Kopako Industrial Reserve, Maramarua, New Zealand, from 2019-11-15,
  with renewals to 2053, at NZD 140,000 a year plus a NZD 30,000 management fee
  ([test site lease](https://www.sec.gov/Archives/edgar/data/1819994/000119312521200567/d169841dex1016.htm))
  [FACT-SS]. Every flight Rutherford is fired in acceptance (200 seconds,
  document 02 Key figures). The stands' capacity is [UNKNOWN].
- **A second line's cost: not disclosed** [UNKNOWN]. The bound is the books.
  At 2021-12-31, the whole company's gross property was $87.5M: machinery,
  equipment, vehicles and furniture $24.8M, buildings and improvements $25.1M,
  launch site assets $9.6M, construction in progress $22.4M
  ([FY2022 10-K R69](https://www.sec.gov/Archives/edgar/data/1819994/000095017023006499/R69.htm))
  [FACT-SS]. That was with the 52-a-year Auckland line, the Long Beach engine
  and avionics lines, the test site and two complexes standing, beside the
  first acquired spacecraft businesses. So one Electron line of 52 a year, in
  leased buildings, is tens of millions of dollars of equipment and fit-out,
  about $10M to $50M [ESTIMATE, bounded by those classes], not hundreds of
  millions. The factory's real cost at scale is the semi-variable overhead of
  each line (document 03 § 3.5, § 3.6), not its machines.

### 3.4 Lines for each cadence

[DERIVED, the measurement § 6: launches over 52 a line, rounded up.]

| Cadence | Lines | Times 2025's build (24) |
|---|---|---|
| 100 a year | 2 | 4.2 |
| 200 a year | 4 | 8.3 |
| 400 a year | 8 | 16.7 |

A line might run faster than 52 once duplicated: Rocket Lab's 2019 aim was a
seven-day manufacturing cycle (document 02 § 2.2). The counts above are the
design rate's, not a ceiling.

## 4. The supply chain for 1,000 to 4,000 Rutherfords a year

### 4.1 Engines and printing

- **What Rocket Lab prints with.** "Rocket Lab manufactures the engines at its
  Long Beach, California facility, which houses dedicated in-house metal 3D
  printing equipment from suppliers including EOS, Nikon SLM Solutions, and
  Renishaw", "supported by Carpenter Technology for metal powders". The parts
  "can be printed in 24 hours"
  ([VoxelMatters, 2026-05-16](https://www.voxelmatters.com/rocket-lab-rolls-the-1000th-rutherford-engine-off-its-production-line/))
  [FACT-SS]. The repository's manufacturing study carries the same from two more
  sources (`research/rocket_lab/manufacturing_capability_2026.md` § 1.1)
  [FACT]. The process is "laser powder bed fusion", "Direct Metal Laser
  Solidification" ([WIKI Rutherford](https://en.wikipedia.org/wiki/Rutherford_(rocket_engine)))
  [FACT-SS].
- **How many machines:** not published [UNKNOWN]. The approach in 2019, in
  Peter Beck's words in a search excerpt (not fetched), was to keep buying
  printers.
- **Engines a year today.** About 24 rockets built in 2025 is about 240 flight
  engines [DERIVED]. The press's "target of around 200 units annually"
  (VoxelMatters, 2026) sits below that and echoes the 2019 plan to build 200 in
  twelve months (document 02 § 2.1), so it reads as a stale figure
  [ESTIMATE]. The 1,000th engine was built in May 2026 (document 02 § 2.1).
- **At scale** [DERIVED on an ESTIMATE, the measurement § 7]:

  | Cadence | Engines | Times 2025 | Printers (1 to 7 machine-days an engine, 75% uptime) |
  |---|---|---|---|
  | 100 a year | 1,000 | 4.2 | 4 to 26 |
  | 200 a year | 2,000 | 8.3 | 7 to 51 |
  | 400 a year | 4,000 | 16.7 | 15 to 102 |

  The bracket's ends are a judgment: one machine-day an engine reads the "24
  hours" as one machine's build; seven allows several machines and slower
  parts. Either way it is tens of machines, not thousands. The acceptance test
  stands (§ 3.3) and powder supply are the other scale items, both unquantified
  [UNKNOWN].

### 4.2 Battery cells

- **What is known.** "The electric pumps are powered by lithium-polymer
  batteries". "The second stage uses three batteries which are "hot swapped""
  and "two of the batteries are jettisoned once depleted"
  ([WIKI Electron](https://en.wikipedia.org/wiki/Electron_(rocket))).
  "The first-stage battery, which has to power the pumps of nine engines
  simultaneously, can provide over 1 MW (1,300 hp) of electric power"
  ([WIKI Rutherford](https://en.wikipedia.org/wiki/Rutherford_(rocket_engine)))
  [FACT-SS]. Rocket Lab makes, assembles and tests the "high-voltage battery
  systems" in Auckland (10-K, § 3.3) [FACT-SS].
- **What is not.** The cell supplier, the cells a rocket and the battery mass
  (document 02 § 3.1) are not public [UNKNOWN]. One search found nothing on
  Electron's cells. The August 2020 payload rise was "mainly due to battery
  advancements" ([WIKI Electron](https://en.wikipedia.org/wiki/Electron_(rocket))),
  so the cells are a performance item as much as a supply one.
- **Reading** [ESTIMATE]. Power-dense commercial lithium-polymer cells for a
  few hundred rockets a year are a small order beside the cell industry's
  output. That output was not sourced here, so this is a judgment, not
  arithmetic. The risk is a qualified single source, which the 10-K's supplier
  language allows (§ 4.4).

### 4.3 Carbon composites

- **Electron's composites are made in Auckland:** "composite tanks, fairings,
  and other launch vehicle structures" (10-K, § 3.3) [FACT-SS]. Rosie the Robot
  produces "all composite parts for an Electron in just 12 hours", against 400
  hours by hand ([WIKI Electron](https://en.wikipedia.org/wiki/Electron_(rocket));
  `research/rocket_lab/manufacturing_capability_2026.md` § 1.2) [FACT]. Rocket
  Lab's automated fiber placement machine from Electroimpact, in Middle River,
  Maryland, is Neutron's (the same study, § 1.3) [FACT]. No such machine for
  Electron was found.
- **At scale** [DERIVED, the measurement § 8]. 400 a year is 4,800 Rosie hours,
  0.55 of one cell running all year, or 1.15 cells on two shifts five days a
  week. Carbon fiber is no constraint by volume: even counting Electron's whole
  dry mass (at most about 1,500 kg, document 02 § 3.1) as fiber, 400 a year is
  600 t, 0.47% of 2024's world demand of 126,500 t ("A demand volume of 126,500
  tons was determined for the 2024 reporting year",
  [Composites United](https://www.composites-united.com/en/composites-united-market-report-2024-published-overview-of-the-current-composites-market-environment/))
  [FACT-SS for the demand; the share an upper bound].
- **The risk is the qualified material, not the volume.** The 10-K lists
  composites among "Key raw materials and components" and says Rocket Lab has
  "contracted with a single vendor or a limited number of vendors to provide
  certain key products or services"
  ([FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/rklb-20251231.htm))
  [FACT-SS].

### 4.4 Avionics and the constraints Rocket Lab names

- **Avionics** are made in-house at Long Beach (§ 3.3) [FACT-SS]. Their chips
  and parts are not itemized [UNKNOWN].
- **What Rocket Lab names** [FACT-SS each]:
  - single or limited vendors for key products (10-K);
  - "in some cases we also purchase various inputs and services from a sole
    source", managed "through carrying increased buffer stock, particularly on
    long-lead items" (FY2025 10-K, Item 1);
  - tariffs and raw-material prices (10-K);
  - restrictions on rare earth minerals (the 10-K's forward-looking
    statements);
  - on the Q3 2026 call, "We control so much of our own supply chain" and
    "There's some critical minerals and whatnot that continue to be a challenge
    for a number of industries".
- **Analysts:** no constraint on Electron's supply chain was found [UNKNOWN; no
  search aimed at analysts was run].
- **Reading** [ESTIMATE]. At 1,000 to 4,000 engines a year the supply chain
  needs more of what Rocket Lab already makes in-house: printers, battery
  lines, composite cells, test stands. None is a technology step, as the chief
  executive says. Its risks are single-source inputs and critical minerals,
  softened by buffer stock. No named wall.

## 5. Lower priority: doglegs, recovery and the status checks

1. **Doglegs for Electron** (below 39 degrees from Mahia, or SSO from a coastal
   site): not searched within the quota. Document 03's open question 8 stands
   [UNKNOWN].
2. **The recovery mass penalty:** the August 2020 payload rise "allows offset
   of mass added by recovery technology"
   ([WIKI Electron](https://en.wikipedia.org/wiki/Electron_(rocket))) [FACT-SS].
   A kilogram figure (about 15 kg) appears only in a search excerpt attributed
   to SpaceNews, not fetched [UNKNOWN as a number]. Reuse has been paused since
   May 2025 (document 01 § 6), so the study's expendable Electron carries no
   recovery mass.
3. **Status checks.**
   - **RFA One's first SaxaVord launch:** "Rocket Factory Augsburg now targets
     2027 for the first launch of RFA ONE from SaxaVord Spaceport in Scotland",
     after "a ground-testing problem in July", with the August window "canceled"
     ([New Space Economy, 2026-11-09](https://newspaceeconomy.ca/2026/11/09/rfa-one-targets-its-first-launch-from-saxavord-in-2027/),
     on RFA's 2026-11-03 statement) [FACT-SS].
   - **Esrange:** no orbital launch was found in 2026 (a search excerpt, not
     fetched); its cost was not searched [UNKNOWN].
   - **The Pacific Spaceport Complex:** construction began in January 1998 and
     the first launch was in August 1998; the original cost is not on Wikipedia
     [UNKNOWN] (repairs after 2014: $26M to $29M)
     ([WIKI PSCA](https://en.wikipedia.org/wiki/Pacific_Spaceport_Complex_%E2%80%93_Alaska))
     [FACT-SS].
   - **Kodiak's pad count:** Wikipedia: "two launch pads", pad 1 for orbital
     launches and pad 2 for suborbital (WIKI PSCA); the spaceport's chief
     executive in July 2026: six pads (document 03 § 2.1) [FACT-SS each; the
     counts conflict, likely counting the pads under refurbishment and
     construction, ESTIMATE].

## 6. From lint 1

- **1.25 and 1.30, the licensed allowance.** Lint 1's line "at most about 132
  launches a year are licensed at Electron's sites today (LC-1 120, LC-2 12)
  and about 141 once LC-4 flies (Kodiak's 9)" becomes **"at most 128 today
  (LC-1 120, LC-2 8) and 137 once LC-4 flies (Kodiak's 9), 164 if Kodiak's 36
  is approved; the Wallops and Kodiak allowances are site-wide and shared, and
  LC-2's carries HASTE"** [DERIVED], on Rocket Lab's FY2025 10-K (§ 1.2). On
  1.30, the operative number is the filing's 8. Whether Wallops' 6
  liquid-fuelled launches bind it further is still open (§ 1.2); if they did,
  126 and 135. Either way the study's point stands: licences, not pads, bind,
  and Mahia is nearly all of the ceiling.
- **1.26, the factory's real rate.** The filings: about 17 built in the nine
  months to 2026-09-30, a 22.7-a-year pace, and about 6 in Q3 (§ 3.1). The
  stated 28 to 33 a year (and November's 32.5) is not in the filings through
  Q3. A Q4 of about 8 would square them; the FY2026 10-K settles it. S1 § 3
  A7's "about 300 a year (28 to 33 rockets)" of engines reads about 230 a year
  on the filings (about 23 rockets) [DERIVED].
- **1.29, a pad's yearly launches.** 50 to 60 a pad stands. The shortest
  same-pad interval flown, 6.9 days, gives 53 (§ 2.2). Pads for 200 to 400 a
  year: 4 to 8 (the measurement § 3).

## 7. Against wave 1 and the repository's research

1. **Document 03 § 1.2, Key figures and § 2.5** carry LC-2 at "up to 12" a
   year. That is the 2018 plan. Rocket Lab's FY2025 10-K says 8, its FY2024
   10-K 9 (§ 1.2 here). The sums 132, 141 and 168 (03, S1, the thesis's
   Revision 1a) become 128, 137 and 164.
2. **Document 03 § 1.2** has the instrument behind LC-1's 120 as [UNKNOWN]:
   the lease deed ties it to Rocket Lab's consents (§ 1.1 here). **§ 3.5**'s
   "LC-1's [licence] covers up to 120 a year" reads better as "LC-1's consents
   permit up to 120 a year".
3. **Document 03 § 1.3 and open question 1**: no same-pad record is published,
   but the launch log gives the shortest same-pad interval flown, 6 d 21 h 17
   min (§ 2.2 here).
4. **S1 § 3 A7** ("Engines would go from about 300 a year (28 to 33
   rockets)") rests on the stated pace. The filings give about 240 in 2025 and
   about 230 a year in 2026 (§ 3.1, § 4.1 here).
5. **`research/rocket_lab/manufacturing_capability_2026.md`** § 1.1 and the
   BLUF carry "a ~200-units-per-year target" for Rutherford. 2025's builds imply
   about 240 [DERIVED], so the target reads as a 2019 figure the 2026 press
   repeated (§ 4.1 here). Its § 1.2 "every 18-20 days" is older than the
   filings' about 24 a year (2025). Both are noted for the investor's word on
   the repository's research, not edited here.
6. **New to the study:** New Zealand's debris total (1,000, a running total)
   and Mahia's lease end (2036 at the latest). Neither appears in wave 1's
   documents or S1.

## Sources

**Rocket Lab's filings and exhibits (RL)**
- [FY2025 10-K (filed 2026-02-26), main document](https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/rklb-20251231.htm)
- [FY2024 10-K (filed 2025-02-27), main document](https://www.sec.gov/Archives/edgar/data/1819994/000162828025008724/rklb-20241231.htm)
- [Q3 2026 10-Q, via Boardroom Alpha](https://www.boardroomalpha.com/sec/rklb-10-q-2026-11-09-0001819994-26-000074)
- [Q3 2026 10-Q, R58 (property, plant and equipment)](https://www.sec.gov/Archives/edgar/data/1819994/000181999426000074/R58.htm)
- [FY2022 10-K, R69 (property, plant and equipment)](https://www.sec.gov/Archives/edgar/data/1819994/000095017023006499/R69.htm); [its FilingSummary.xml](https://www.sec.gov/Archives/edgar/data/1819994/000095017023006499/FilingSummary.xml)
- [FY2024 10-K, R74 (property, plant and equipment)](https://www.sec.gov/Archives/edgar/data/1819994/000162828025008724/R74.htm); [its FilingSummary.xml](https://www.sec.gov/Archives/edgar/data/1819994/000162828025008724/FilingSummary.xml)
- [Exhibit 10.14: Amended and Restated Deed of Lease of Rural Land, the Proprietors of Tawapata South and Rocket Lab Limited (Mahia)](https://www.sec.gov/Archives/edgar/data/1819994/000119312521200567/d169841dex1014.htm)
- [Exhibit 10.15: Launch Site Access and Operations Support Agreement (LC-2), Rocket Lab USA and the Virginia Commercial Space Flight Authority](https://www.sec.gov/Archives/edgar/data/1819994/000119312521200567/d169841dex1015.htm)
- [Exhibit 10.16: Deed of Lease, Kopako Industrial Reserve, Maramarua (engine test sites)](https://www.sec.gov/Archives/edgar/data/1819994/000119312521200567/d169841dex1016.htm)
- [The 2021 S-4's filing index](https://www.sec.gov/Archives/edgar/data/1819994/000119312521200567/0001193125-21-200567-index.html); [EDGAR's 10-K list for the company](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001819994&type=10-K&dateb=&owner=include&count=40)
- [Q3 2026 earnings call transcript (Mitrade), 2026-11-09](https://www.mitrade.com/insights/news/live-news/article-8-2246127-20261110)

**Regulators, rules and governments (REG)**
- [14 CFR 450.31 (Cornell LII)](https://www.law.cornell.edu/cfr/text/14/450.31)
- [14 CFR 450.47 (Cornell LII)](https://www.law.cornell.edu/cfr/text/14/450.47)
- [National: "Space launch limits increased to support growth", 2026-02-12](https://www.national.org.nz/news/20260212-hon-judith-collins-space-launch-limits-increased-to-support-growth)
- [NASA: Wallops Island shoreline restoration EA (not the launch expansion)](https://www.nasa.gov/goddard/memd/nepa/shoreline/)
- [NASA: Wallops site-wide EIS page](https://www.nasa.gov/goddard/memd/nepa/wallops-sitewide-eis) (no launch counts on the page)

**Press and others (PRESS, WIKI)**
- [DLA Piper: "Beyond our limits: New Zealand increases its space launch limit", 2026-02-27](https://www.dlapiper.com/en-us/insights/publications/2026/02/beyond-our-limits-new-zealand-increases-its-space-launch-limit)
- [RNZ: "Government increases New Zealand space launch limit to 1000", 2026-02-12](https://www.rnz.co.nz/news/national/586696/government-increases-new-zealand-space-launch-limit-to-1000)
- [RMLA: "NZ Space Agency grants first launch and facility licences", 2019-05-02](https://www.rmla.org.nz/news/2019/05/02/nz-space-agency-grants-first-launch-and-facility-licences)
- [Wairoa District Council: "Mahia still number one for Rocket Lab launches", 2018-10-29](https://wairoadc.govt.nz/our-council/news/article/236/mahia-still-number-one-for-rocket-lab-launches)
- [Gisborne Herald: "Rocket Lab chooses Mahia for space launches"](https://www.nzherald.co.nz/gisborne-herald/news/rocket-lab-chooses-mahia-for-space-launches/EZWZZ4ROBNFCFN3UFSIZY4ILWA) (consents, no launch count)
- [Hawke's Bay Today: "Rocket Lab expanding its Mahia complex for more frequent launches", 2019-12-18](https://www.nzherald.co.nz/hawkes-bay-today/news/rocket-lab-expanding-its-mahia-complex-for-more-frequent-launches/FSM7EGIEKUXWVDSOYUYITQJ6FU)
- [Hawke's Bay Today: "Rapid-fire launches planned at Rocket Lab's Mahia complex", 2018-08-06](https://www.nzherald.co.nz/hawkes-bay-today/news/rapid-fire-launches-planned-at-rocket-labs-mahia-complex/7EMD7VFWQK43XFL3QI6P6UCB5Q) (no count)
- [TechCrunch: "NASA is expanding its Wallops Island facility to support three times as many launches", 2024-05-03](https://techcrunch.com/2024/05/03/nasa-is-expanding-its-wallops-island-facility-to-support-three-times-as-many-launches/)
- [Juneau Empire: "Number of rocket launches could take off in Kodiak", 2019-02-27](https://www.juneauempire.com/news/number-of-rocket-launches-could-take-off-in-kodiak)
- [New Space Economy: "Kodiak spaceport adds pads and upgrades payload processing", 2026-10-29](https://newspaceeconomy.ca/2026/10/29/kodiak-spaceport-adds-pads-and-upgrades-payload-processing/)
- [Alaska Public: "Kodiak spaceport relies on more than rocket launches to generate revenue", 2024-10-11](https://alaskapublic.org/news/2024-10-11/kodiak-spaceport-relies-on-more-than-rocket-launches-to-generate-revenue)
- [Advanced Television: "Rocket Lab backing new Alaska launch pads", 2026-11-02](https://www.advanced-television.com/2026/11/02/rocket-lab-backing-new-alaska-launch-pads/) (a search result, not read)
- [New Space Economy: "RFA One targets its first launch from SaxaVord in 2027", 2026-11-09](https://newspaceeconomy.ca/2026/11/09/rfa-one-targets-its-first-launch-from-saxavord-in-2027/)
- [satnews: "New production facility for Rocket Lab in New Zealand has been unveiled", 2018-10-16](https://satnews.com/2018/10/16/new-production-facility-for-rocket-lab-in-new-zealand-has-been-unveiled/)
- [VoxelMatters: "Rocket Lab rolls the 1,000th Rutherford engine off its production line", 2026-05-16](https://www.voxelmatters.com/rocket-lab-rolls-the-1000th-rutherford-engine-off-its-production-line/)
- [Composites United: market report 2024 overview](https://www.composites-united.com/en/composites-united-market-report-2024-published-overview-of-the-current-composites-market-environment/)
- [Wikipedia: Rocket Lab Launch Complex 1](https://en.wikipedia.org/wiki/Rocket_Lab_Launch_Complex_1)
- [Wikipedia: List of Electron launches](https://en.wikipedia.org/wiki/List_of_Electron_launches)
- [Wikipedia: Electron (rocket)](https://en.wikipedia.org/wiki/Electron_(rocket))
- [Wikipedia: Rutherford (rocket engine)](https://en.wikipedia.org/wiki/Rutherford_(rocket_engine))
- [Wikipedia: Pacific Spaceport Complex - Alaska](https://en.wikipedia.org/wiki/Pacific_Spaceport_Complex_%E2%80%93_Alaska)

**Refused or empty, for later research:** `faa.gov` (HTTP 403: its NEPA
documents and licence pages), `legislation.govt.nz` (HTTP 403), `linz.govt.nz`
(HTTP 403), `environment.govt.nz` (a redirect loop), `mbie.govt.nz` (no text
returned), `federalhiringdata.com` (HTTP 403), `ecfr.gov` (redirected to a
block page; Cornell LII served the rule), `scoop.co.nz` (no text returned).

**The repository and this wiki:** documents 01 (Key figures, Open questions),
02 (§ 2.1, § 2.2, § 3.1, Key figures) and 03 (§ 1 to § 3, Open questions);
S1 § 3; lint 1, 1.25, 1.26, 1.29, 1.30;
`research/rocket_lab/manufacturing_capability_2026.md` § 1.1 to § 1.3;
`research/rocket_lab/neutron/launch_cost_economics.md` § 4.1.

## Open questions and uncertainties

1. **The consent behind Mahia's 120.** Its text, its conditions, and whether a
   variation for more launches is a council's decision of days or months. The
   deed names "consents" without quoting them. The New Zealand launch and
   facility licences' conditions (any launch count) and the facility licence's
   renewal after May 2024 were not found.
2. **LC-2's 8.** Why it fell from 9 to 8; whether it counts HASTE and orbital
   Electron alike; and whether Wallops' 6 liquid-fuelled launches bind it.
3. **Wallops' expansion to 52.** Its final assessment, projected for December
   2025, was not found. A search excerpt (not fetched) cites NASA's Inspector
   General expecting it in December 2026.
4. **Kodiak.** The request for 36 (pending since at least 2019); orbital
   Electron from LC-4; Rocket Lab's spend there (the 2026-11-02 "Rocket Lab
   backing new Alaska launch pads" was not read); the first pad's completion
   (due January 2027).
5. **New Zealand's debris total.** How many launches counted against it by
   February 2026, and whether only orbital launches count. "Expected to be
   reached this year" (2026) sits oddly with LC-1's 88 launches to 2026-11-27.
   The projection "not before 2050" assumes a rate far below Mahia's 120.
6. **Mahia past 2036.** The lease's last renewal ends on 2036-11-30.
7. **Running costs.** Wallops' per-mission fee (redacted), Kodiak's fee
   (unpublished), Electron's third-party insurance premium and its FAA coverage,
   site upkeep, and today's site crews.
8. **The FY2026 10-K** (about February 2027): vehicles built in 2026, which
   settles the stated pace against the filings (lint 1, 1.26).
9. **A second line's cost; the printer count; the battery cell supplier and
   mass; the test stands' capacity** for 4,000 acceptance tests a year.
10. **A site abroad.** Whether a GHOST site outside the US and New Zealand
    needs a treaty like LC-1's, and which countries have one.
11. **Not searched within the quota:** doglegs for Electron (03's open question
    8); the recovery mass (about 15 kg in a search excerpt only); Esrange's
    cost and first orbital launch; analysts on Electron's supply chain; the
    cost and length of an FAA environmental assessment for a small-launch site.

## Terms

- **Resource consent, the Resource Management Act (RMA)**: a New Zealand
  council's permission for a land use, under the RMA; Mahia's (2015) carries
  the 120 launches a year.
- **Outer Space and High-altitude Activities Act 2017 (OSHAA)**: New Zealand's
  space law; its **launch licence** (a vehicle), **facility licence** (a
  launch site) and **payload permit** (each payload).
- **The EEZ debris rule, marine consent**: New Zealand's permitted-activity
  rule letting launches drop debris in its exclusive economic zone (EEZ), now
  1,000 launches in all; past it, a fully notified marine consent each launch.
- **The bilateral treaty**: the US and New Zealand agreement that lets US
  launch technology fly from LC-1 (a technology safeguards agreement).
- **Part 450, vehicle operator licence**: the FAA's launch and reentry
  licensing rule (14 CFR Part 450) and the licence it grants.
- **NEPA; EA, EIS, FONSI, written re-evaluation, categorical exclusion**: the
  US environmental law the FAA and NASA follow before licensing or expanding;
  its documents: an environmental assessment, an environmental impact statement
  (a programmatic one, PEIS, covers a whole site), a finding of no significant
  impact, a review of an earlier document, and an exclusion for actions with no
  significant effect.
- **Maximum probable loss (MPL)**: the FAA's estimate of the third-party loss a
  licensee must insure against, set licence by licence.
- **WISE EA**: NASA's Wallops Island Southern Expansion assessment (18 to 52
  launches a year), not issued as of this document.
- **VCSFA, Launch Support Fee**: the Virginia Commercial Space Flight
  Authority (Virginia Space), which runs the Mid-Atlantic Regional Spaceport;
  its per-mission fee to Rocket Lab for LC-2's range and support.
- **AAC**: the Alaska Aerospace Corporation, the state corporation that owns and
  runs the Pacific Spaceport Complex at Kodiak.
- **Tawapata South, Onenui Station; launch fee; option land**: the Māori
  incorporation that leases Mahia's site to Rocket Lab, and its station; the
  lease's per-lift-off fee; land the lease lets Rocket Lab take later.
- **Launch site assets**: Rocket Lab's balance-sheet class for its launch
  sites ($26.9M gross at 2026-09-30).
- **Same-pad interval**: the time between two launches from one pad (the
  shortest flown: 6 d 21 h 17 min); a pad recycle time is the shortest a pad
  allows (unpublished).
- **A line (factory)**: one Electron production line, built for 52 a year (an
  Electron a week).
- **DMLS, laser powder bed fusion**: the metal printing that makes Rutherford's
  chamber, injectors, pumps and valves; **EOS, Nikon SLM Solutions, Renishaw**:
  the printers' makers; **Carpenter Technology**: the powder supplier.
- **Maramarua (Kopako Industrial Reserve)**: Rocket Lab's engine and stage test
  site in New Zealand.
- **RFA, RFA One**: Rocket Factory Augsburg and its small rocket, to fly from
  SaxaVord.
