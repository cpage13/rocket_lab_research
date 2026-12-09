# What a small satellite will pay to reach orbit, 2029 to 2035 (topic 07, wave 2)

Corrected 2026-12-08, lint 2 fixes d8 and a18 (b): November 2025's tag; the price rise marked nominal with its 2026-dollar reading; 'Against' item 10 settled; Electron at scale marked 2026 dollars (M6); RFA One's figures given their bases; the span on S2's deflated central (M13 § 6.2).


Status: reviewed (linted once; the sources behind the tables re-checked before the move (2026-12-08)); wave 2, written 2026-12-08. Measurement:
`research/rocket_lab/electron/scale/measurements/launch_price_benchmark_12_08.py`, writing
`research/rocket_lab/electron/scale/measurements/launch_price_benchmark_12_08.txt` (run
`PYTHONDONTWRITEBYTECODE=1 python3 -I <script>`; 15 checks, 0 failed; a second
run writes the same bytes); "the measurement" below, cited by its section.

**Conventions.** Tags as in the wiki: [FACT] (two or more independent
sources), [FACT-SS] (one source), [DERIVED] (arithmetic shown, in the
measurement), [ESTIMATE], [UNKNOWN] (never invented). Money is US dollars. "A
kilogram" for a dedicated rocket is its launch price over its payload to that
orbit ("full rocket"); "a lone satellite" pays the whole price over its own
mass. Foreign prices keep their own currency beside the dollar figure,
converted at the Federal Reserve's H.10 rates for 2026-12-04 (CNY 6.6701 a
dollar, $1.0841 a euro, Rs 92.97 a dollar) [FACT]
([Federal Reserve H.10](https://www.federalreserve.gov/releases/h10/current/default.htm),
released 2026-12-07). Every price carries its vintage and its kind: a
published price, an index's figure, a target for a rocket not yet in service,
or a cost. Nothing here projects a price into 2029 to 2035: no seller has
published one.


## Summary


**No red flag. One sharpening of S1's red flag:** the rideshare freeze past
late 2028 is reported by five outlets but confirmed by no SpaceX statement,
and one secondary site reports SpaceX's storefront and user's guide showing no
cutoff; what this pass found is no SpaceX price or slot published past 2027
(2028's price is missing too), and aggregators already filling 2027 to 2029
with whole rockets they charter.

1. **What replaces Transporter and Bandwagon after 2028: aggregators' own
   chartered rockets, at unpublished prices they say will be higher.** Five
   reports say SpaceX stopped taking rideshare bookings for dates past late 2028
   (fetched: Satnews 2026-07-20, SpaceQ 2026-08-06, Fortune 2026-10-30; through
   other outlets: Bloomberg Law 2026-07-24, the Wall Street Journal 2026-09-21);
   SpaceX has made no statement, and one secondary site reports that as of
   2026-10-02 its rideshare page still sold at $350,000 for 50 kg and that its
   Rideshare Payload User's Guide v11 (2026-08-15) mentions no cutoff (Orbital
   Intel) [FACT-SS]. Booked in its place: Exolaunch's two chartered Falcon 9s
   (Exo-1 no earlier than late 2027, Exo-2 in 2028), SEOPS's Waymaker-1 to SSO,
   90% sold (by Payload's account), and a mid-inclination Waymaker flight on the
   Falcon 9 first bought for its Darkstar-1 GTO mission (both 2028), Portal
   Space Systems' whole Falcon 9 (2028), SEOPS's multi-launch rideshare on
   Stoke's reusable Nova Block 2 "as early as 2029", SEOPS's five dedicated Isar
   Spectrums (2028 to 2030), and Exolaunch's whole-bay Starship for Starfall
   (2029, a return-to-Earth mission, not orbit deployment). No aggregator
   publishes a price; SEOPS says its rides will likely cost more than SpaceX's
   past rideshares. SpaceX's S-1 (2026-05-20) and prospectus (2026-06-12) contain
   both "Starship" and "rideshare" but exceed the fetch tool's limit, unread.
   *Confidence: high that no SpaceX price or slot was found past 2027 and that
   aggregators charter whole rockets for 2027 to 2029; medium on the freeze
   itself; low on any post-2028 price.*
2. **Starship's rideshare: none.** No program, price, dispenser standard or
   small-payload user's guide as of October 2026; every 2026 Starship payload was
   Starlink (document 04, § 5); the one aggregator contract is Exolaunch's
   whole-bay Starfall mission for 2029. *Confidence: medium-high.*
3. **SpaceX's price, dated.** $6,000/kg through 2024 ($300,000 for 50 kg), $6,500
   at Transporter-15 (November 2025), $7,000 in 2026, $7,500 for 2027: steps of
   $500 a year from 2024 [FACT] each, November 2025 [FACT-SS] (two New Space Economy articles, one publisher). The 2027 price now has two publishers
   (SpaceNexus, which read SpaceX's price list on 2026-10-11, and Advanced
   Television). Payload's March 2023 "$6,500" stands against 2024's $6,000:
   unsettled; the Wayback Machine is closed to the fetch tool. Bandwagon:
   $300,000 for 50 kg ($6,000/kg) in 2025 [FACT]; $7,000/kg in 2026 by one
   source, "upon inquiry" by two. *Confidence: high for 2024 to 2027, low for
   2023, medium on Bandwagon.*
4. **Neutron's rideshare: none announced.** Rocket Lab sells Neutron whole at a
   $70M base price; its manifest is "toward full capacity through the end of the
   decade" (Rocket Lab, 2026-08-10), and Kepler, which flew its first 33
   satellites by rideshare, booked a dedicated Neutron for no earlier than 2028. Filled to SSO, a
   $70M Neutron is $6,667 to $8,235/kg [DERIVED on ESTIMATE], about SpaceX's
   rideshare price before an aggregator's margin. *Confidence: high (none
   announced).*
5. **Small and medium launchers.** None publishes a price for 2029 to 2035; the
   latest anchors, a full rocket to SSO a kilogram: the Western rockets flying
   $14,286 (Spectrum) to $43,500 (Electron), Firefly Alpha $23,810 to $27,937;
   Ceres-1 $15,000 and India's SSLV $14,000; Vega-C $23,127 (a 2022 price); the
   lower figures are a target or a stated cost: RFA One's $6,505 (on EUR 3M = $3.25M) to $7,200 (on the index's $3.6M) (a
   2021 target for an unflown rocket) and Kinetica-1's $7,496 (a stated cost a
   kilogram, orbit not given). A lone 100 kg satellite buying one pays $36,000 to
   $176,000/kg. Status, December 2026: Spectrum reached orbit (2026-09-05);
   Alpha 7 flights, 3 successes; Gilmour's second flight and Astra's Rocket 4
   both no earlier than Q1 2027; RFA One and Miura 5 unflown; Maia in 2027;
   Kinetica-1 17 launches (16 successes), Ceres-1 24 (22). *Confidence: medium on
   status; low on prices (single sources, mostly an index's figures and
   targets).*
6. **Tugs.** No current price from D-Orbit, Exotrail or Impulse; Momentus
   states roughly $15,000/kg (year and scope unstated); Launcher's Orbiter list
   ($8,000 to $25,000/kg with the ride) is no longer on Launcher's site. Tugs
   ride on rideshare, so after 2028 they ride the aggregators' rockets.
   *Confidence: medium-low.*
7. **The benchmark, 2029 to 2035, as ranges** (the measurement, § 5). To SSO:
   SpaceX rideshare [UNKNOWN], last published $7,000 (2026) to $7,500 (2027); an
   aggregator's ride, unpublished and stated to be above SpaceX's past prices, on
   rockets that cost $5,692 (Falcon 9 full) to $6,667 to $8,235 (Neutron full) a
   kilogram before margin; a dedicated small launcher $14,286 to $43,500 for the
   Western rockets flying, $14,000 to $15,000 for the SSLV and Ceres-1, down to
   $6,505 on RFA One's 2021 target (EUR 3M = $3.25M); rideshare with a tug $8,000 to $25,000 (a
   historical list). To a mid-inclination LEO: Bandwagon [UNKNOWN], last $6,000
   (2025) to $7,000 (2026, one source); aggregators unpublished (SEOPS's
   mid-inclination flight in 2028, Stoke Nova from 2029) on rockets costing $4,229
   (Falcon 9 full) to $5,385 (Neutron full) a kilogram; dedicated rockets' LEO
   figures are published maxima at differing orbits ($8,400 to $17,087 for those
   flying), not like for like. The investor's comparison price, $7,000/kg, is the last published
   SpaceX price; past 2028 the comparison is with an unpublished aggregator price
   above it, or with dedicated small launchers at 2 to 6 times it.
   *Confidence: medium on the anchors; no 2029 to 2035 price exists.*
8. **From lint 1, applied.** Electron at $8.7M (document 01's measure) is
   $43,500/kg to a 500 km SSO and $30,851 to $32,222/kg to a working 500 km LEO
   (270 to 282 kg; $31,522 to $32,830 at Bandwagon's 45 degrees), not 04's
   $29,000 on 300 kg. Document 04 and M5's output already carry $8.7M, so no
   1.036 scaling is applied here. Electron at scale (central, today's margin,
   $20,646 to $26,944/kg to SSO (M6: the fit on the nominal record, projected in 2026 dollars); M6's section 5, S1 § 1) is 2.75 to 3.85 times
   SpaceX's last rideshare prices, 0.47 to 1.89 times the Western small launchers
   flying and 1.38 to 1.80 times Ceres-1. On S2's deflated central (M13 § 6.2) the same span, $15,536 to $21,009/kg, is 2.07 to 3.00 times SpaceX's last prices, 0.36 to 1.47 times the Western range here and 0.56 to 1.50 times the dedicated launchers flying with Electron aside ($14,000 to $27,937); the figures above are the nominal reading. *Confidence: high on the arithmetic.*

## Key figures

| Item | Value | Basis | Source |
|---|---|---|---|
| Rideshare bookings past late 2028 | closed, by five reports (July to October 2026; three fetched, two through other outlets); no SpaceX statement; by one secondary site, SpaceX's page still sold on 2026-10-02 and its user's guide v11 (2026-08-15) names no cutoff | [FACT] that it is reported; [FACT-SS] the storefront; [UNKNOWN] SpaceX's own position | Satnews; SpaceQ; Fortune; Bloomberg Law (via Orbit Alpha); WSJ (via Orbital Intel); Orbital Intel |
| SpaceX SSO rideshare, 2027 | $7,500/kg | [FACT] (two publishers of SpaceX's list) | SpaceNexus (checked 2026-10-11); Advanced Television 2026-11-24 (excerpt, document 04) |
| SpaceX SSO rideshare, 2026 | $350,000 for 50 kg, then $7,000/kg | [FACT] | New Space Economy 2026-02-27; Orbital Intel; SpaceNexus |
| SpaceX SSO rideshare, Nov 2025 | $325,000 for 50 kg ($6,500/kg) | [FACT-SS] (two New Space Economy articles, one publisher) | New Space Economy 2026-01-09 (document 04) and 2026-02-27 |
| SpaceX SSO rideshare, 2024 | about $6,000/kg; $300,000 for 50 kg | [FACT] | Via Satellite 2024-08-21; New Space Economy 2026-02-27 |
| SpaceX SSO rideshare, 2019 to 2026, in 2026 dollars | the rise is nominal: 2019's $5,000 is $6,515 in 2026 dollars, so the real rise to 2026 is about 7%, 1% a year | [DERIVED] | § 1.6 |
| SpaceX SSO rideshare, Mar 2023 | $6,500/kg (from $5,500) | [FACT-SS]; against 2024's $6,000 | Payload 2023-03-01 |
| Bandwagon, 2025 | $300,000 for up to 50 kg ($6,000/kg) | [FACT] | New Space Economy 2026-02-27; Next Spaceflight (Bandwagon-4) |
| Bandwagon, 2026 | $7,000/kg, or not published | [FACT-SS]; disputed | SpaceNexus; against it Orbital Intel and New Space Economy |
| Starship rideshare | no program, price, dispenser standard or small-payload guide (Oct 2026) | [UNKNOWN] (a finding) | Orbital Intel; New Space Economy 2026-10-28 (document 04) |
| Aggregators' chartered Falcon 9s | Exolaunch Exo-1 (NET late 2027), Exo-2 (2028); SEOPS Waymaker-1 (SSO by Payload's account, 2028, 90% sold) and a mid-inclination Waymaker flight on the Falcon 9 bought for Darkstar-1 (2028, flying first); Portal (2028) | [FACT] (dates); prices [UNKNOWN] | Satellite Today 2026-05-26; Payload 2026-05-26, 2026-08-17; Orbital Intel |
| Aggregators' price | none published; SEOPS: likely more than SpaceX's past rideshares | [FACT-SS] | Payload 2026-08-17 |
| After 2028 | SEOPS on Stoke Nova Block 2 (from 2029; 15 t to LEO); SEOPS five dedicated Spectrums (2028 to 2030); Exolaunch whole-bay Starship, Starfall (2029) | [FACT-SS] each | Payload 2026-11-17; Wikipedia (Isar Aerospace); Satnews 2026-09-22 |
| Falcon 9 chartered, the rocket alone | $5,692/kg full to SSO, $4,229/kg full to LEO; 9,867 kg to sell to match $7,500/kg | [DERIVED on ESTIMATE] | measurement § 2; document 04 § 2 |
| Neutron | $70M; no rideshare announced; manifest "toward full capacity through the end of the decade"; $6,667 to $8,235/kg full to SSO, $5,385 to LEO | [FACT]; [DERIVED on ESTIMATE] | Rocket Lab via Finviz 2026-08-10; document 04; measurement § 2 |
| Firefly Alpha | $15M to $17.6M; 630 kg to 500 km SSO; $23,810 to $27,937/kg | [FACT]; [DERIVED] | Wikipedia; NewSpace Index |
| Isar Spectrum | $10M (the FT); 700 kg SSO; $14,286/kg | [FACT-SS]; [DERIVED] | NewSpace Index |
| RFA One | EUR 3M (2021) or $3.6M; 500 kg to 500 km SSO; $6,505/kg on EUR 3M = $3.25M, $7,200/kg on the index's $3.6M | [FACT-SS] (target); [DERIVED] | Wikipedia; NewSpace Index; ESA via document 04 |
| Astra Rocket 4 | $5M; 350 kg to 500 km SSO; $14,286/kg; not flown, NET Q1 2027 | [FACT-SS] (target) | NewSpace Index; Wikipedia; Space Launch Now |
| Gilmour Eris | $7M; 215 kg; $32,558/kg; second flight NET Q1 2027 | [FACT-SS] (target) | NewSpace Index; Space Launch Now |
| Vega-C | EUR 48M (2022); 2,250 kg to 500 km polar; $23,127/kg | [FACT-SS]; [DERIVED] | Wikipedia |
| Ceres-1 | $4.5M; 300 kg to 500 km SSO; $15,000/kg | [FACT] | Wikipedia (document 04); NewSpace Index |
| Kinetica-1 | CNY 50,000/kg stated cost (Oct 2025) = $7,496/kg, orbit not given | [FACT-SS]; [DERIVED] | Yicai 2025-10-23 |
| Kinetica-2 (medium) | CNY 30,000/kg = $4,498/kg | [FACT-SS] | SCMP excerpt (document 04); Yicai (a projection) |
| SSLV | $4.2M; 300 kg SSO; $14,000/kg (cost Rs 30 to 35 crore: $10,756 to $12,549/kg) | [FACT-SS] | NewSpace Index; Wikipedia (document 04) |
| PSLV rideshare | no published price; generally above Transporter's rate | [FACT-SS] | New Space Economy 2026-02-27 |
| Momentus | roughly $15,000/kg (year, scope unstated) | [FACT-SS] | Wikipedia (Vigoride) |
| Launcher Orbiter | $8,000 to $25,000/kg with the ride (historical); not on Launcher's current site | [FACT-SS] | Launcher (document 04); launcherspace.com |
| Electron at $8.7M | $43,500/kg SSO (200 kg); $30,851 to $32,222/kg LEO (270 to 282 kg); $31,522 to $32,830/kg at 45 degrees | [DERIVED] | measurement § 6; S1 § 8 (e) |

## 1. SpaceX after 2028

### 1.1 What SpaceX itself says: nothing found

No SpaceX statement on the freeze was found. SpaceQ says SpaceX "has not
issued an official statement" ([SpaceQ, 2026-08-06](https://spaceq.ca/spacexs-rideshare-freeze-what-it-means-for-the-smallsat-market-and-canada/));
Orbital Intel says the same and adds that SpaceX's own storefront contradicts
the trade reports: as of 2 October 2026 SpaceX's rideshare page was still live,
still showed $350,000 for up to 50 kg, and its booking search still took
queries, and the Rideshare Payload User's Guide v11, published 15 August 2026,
weeks after the first reports, "makes no mention of a booking cutoff" or of a
phase-out ([Orbital Intel](https://www.orbitalintel.org/launch/spacex-rideshare-program-explained/),
undated; its latest dated reference is 2 October 2026). [FACT-SS]

SpaceX's own filings may say more. SpaceX filed an S-1 on 2026-05-20 and its
final prospectus (424B4) on 2026-06-12 (ticker SPCX); the SEC's full-text search
finds both "Starship" and "rideshare" in them, and in Momentus's 10-Q of
2026-11-20 ([EDGAR full-text search](https://efts.sec.gov/LATEST/search-index?q=%22Starship%22%20%22rideshare%22&dateRange=custom&startdt=2026-01-01&enddt=2026-12-08&forms=10-Q,10-K,8-K,S-1,424B4)).
Both SpaceX files exceed the fetch tool's 10 MB limit, so their passages are
unread [UNKNOWN] (open questions, item 1). The press coverage of the S-1 that a
search found reported revenue, Starlink and Starship's cost goals, not rideshare. Momentus's 10-Q names
"changes in SpaceX's rideshare program" among its risks; the sec.gov rendering
stops in the notes, before its risk factors
([Momentus 10-Q, 2026-11-20](https://www.sec.gov/Archives/edgar/data/1781162/000162828026075311/mnts-20260930.htm)).

### 1.2 The reported freeze: five reports, existing manifests fly

- Satnews (2026-07-20), from operators and integrators: no new Transporter or
  Bandwagon bookings beyond late 2028; Fortune (2026-10-30) the same, both
  fetched in wave 1; Bloomberg Law (2026-07-24) through Orbit Alpha's account
  (document 04, § 1).
- SpaceQ (2026-08-06): multiple sources say SpaceX stopped taking Transporter and
  Bandwagon bookings beyond late 2028, citing a fully booked Falcon 9 manifest.
- The Wall Street Journal (2026-09-21), as Orbital Intel reports it: SpaceX
  stopped selling shared Falcon 9 missions, leaving operators no slots past 2028
  (not fetched).
- Payload (2026-08-17): SpaceX is "reportedly not taking orders" for Transporter
  after late 2028 or early 2029
  ([Payload](https://payloadspace.com/seops-doubles-down-on-waymaker-dedicated-rideshare-program/)).
  By November Payload writes it as settled: the coming US launch shortage is
  "mainly" due to SpaceX "sunsetting its Transporter rideshare program"
  ([Payload, 2026-11-10](https://payloadspace.com/rocket-lab-ups-neutron-launch-price-ahead-of-27-debut/)),
  and SpaceX "prepares to sunset its Falcon 9 rideshare programs around 2029"
  ([Payload, 2026-11-17](https://payloadspace.com/seops-signs-rideshare-deal-with-stoke/)).

The freeze closes new bookings, not flights: Transporter and Bandwagon missions
already manifested fly through 2028, with little spare mass left on them
(Orbital Intel, citing SpaceQ). Some operators expect SpaceX to extend Falcon 9
rideshare if Starship's commercial service is slow; Orbital Intel calls that an
unverified customer assumption. [FACT that five outlets report it, the sources
being operators, integrators and customers who may overlap; [UNKNOWN] whether
SpaceX would sell a rideshare slot past 2028]

### 1.3 Falcon 9's commercial wind-down

Not re-researched here: document 04, § 2 holds it (Fortune and New Space
Economy: commercial customers move to Starship from 2028, a few Falcon 9
flights kept for government missions through 2030). Two things add to it. The
aggregators' charters (section 2.1) show SpaceX still selling whole Falcon 9s
for 2027 and 2028, now to resellers. And SEOPS's Waymaker and Exolaunch's Exo
missions are what Advanced Television's "wholesale" model (document 04, § 1)
looks like in practice: SpaceX sells the rocket, the aggregator sells the seats.

### 1.4 Starship's rideshare

None, as of October 2026. Orbital Intel: SpaceX has published no Starship
rideshare program, no Starship rideshare price and no public Starship payload
user's guide; the rideshare guide revised in August 2026 covers Falcon 9 alone,
and Starship has opened no booking channel for small payloads [FACT-SS]. New
Space Economy (2026-10-28, document 04, § 5): Starship's dispenser so far is a
slot for flat-packed Starlinks, and builders cannot finish interfaces until
SpaceX publishes commercial ones [FACT-SS]. An extended search found no later
announcement. First rideshare flight: none scheduled [UNKNOWN].

The one aggregator contract on Starship: Exolaunch signed with SpaceX for a
dedicated Starfall mission in 2029, buying the full payload bay for a
return-to-Earth microgravity service (products, samples and hardware brought
back to customers), not to place satellites in orbit
([Satnews, 2026-09-22](https://satnews.com/2026/09/22/exolaunch-contracts-dedicated-spacex-starship-mission-for-2029-starfall-return-to-earth-program/)).
No price [UNKNOWN]. It is the wholesale pattern again: SpaceX sells a whole
vehicle to an aggregator.

### 1.5 The 2027 price: a second source

Document 04 had $7,500/kg for 2027 from one search excerpt (Advanced
Television, 2026-11-24). SpaceNexus now gives it from SpaceX's own price list:
its cost guide, "Data as of: 2026-10-11", checked "the rideshare price list
behind rideshare.spacex.com" on 2026-10-11 and gives "2027 published rate:
$7,500/kg" with $7,000/kg and a $350,000 minimum for 2026
([SpaceNexus guide](https://spacenexus.us/guide/space-launch-cost-comparison.md));
its marketplace listing quotes SpaceX's rideshare calculator at $7,000/kg for
2026 launches and $7,500/kg for 2027, adding that SpaceX has not confirmed the
listing ([SpaceNexus listing](https://spacenexus.us/marketplace/listings/falcon-9-rideshare-transporter-program-mlh3vnll)).
[FACT: two publishers of SpaceX's list, one fetched; SpaceNexus is a
marketplace site, so medium confidence] No price is published for 2028. SpaceX
publishes no escalator or price schedule (Orbital Intel) [FACT-SS].

### 1.6 The price history, 2019 to 2027

The Wayback Machine was the planned route to dated copies of SpaceX's page;
the fetch tool refuses web.archive.org outright, so dated press stands in
(measurement § 1):

| As of | SSO price | Per kg | Basis | Sources |
|---|---|---|---|---|
| late 2019 | $1M for 200 kg | $5,000 | [FACT] | document 04, § 1 |
| Oct 2022 | $275,000 for 50 kg | $5,500 | [FACT] | Teslarati (document 04); [New Space Economy, 2026-02-27](https://newspaceeconomy.ca/2026/02/27/satellite-ridesharing-market-analysis-2026/) |
| Mar 2023 | not given | $6,500 ("from $5,500 per kg to $6,500 per kg", 18%) | [FACT-SS] | [Payload, 2023-03-01](https://payloadspace.com/spacex-increases-rideshare-prices/) |
| 2024 | $300,000 for 50 kg | about $6,000 | [FACT] | [Via Satellite, 2024-08-21](https://www.satellitetoday.com/opinion/2024/08/23/5-years-of-spacex-rideshare-missions-the-spoils-of-monopoly/) ("an entry price of $6,000 per kilogram"); New Space Economy, 2026-02-27 ("approximately $6,000 per kilogram through 2024") |
| early 2025 (Bandwagon) | $300,000 for 50 kg | $6,000 | [FACT] | New Space Economy, 2026-02-27; Next Spaceflight (section 2.2) |
| Nov 2025 (Transporter-15) | $325,000 for 50 kg | $6,500 | [FACT-SS] (two articles, one publisher) | New Space Economy, 2026-01-09 (document 04) and 2026-02-27 |
| 2026 (Transporter-16 on) | $350,000 for 50 kg | $7,000 | [FACT] | New Space Economy, 2026-02-27; Orbital Intel; SpaceNexus |
| 2027 | not published | $7,500 | [FACT] | SpaceNexus; Advanced Television (section 1.5) |

From 2024 the rate rose $500 a year, $6,000 to $7,500 [DERIVED], so the undated
$6,000 copy of SpaceX's page in document 04 is 2024's price and the "$500 per
kilogram per year since 2024" of 04's sources holds. March 2023 is not settled:
Payload's $6,500 stands against two sources' $6,000 for 2024 (either the rate
fell back, or one figure is wrong). From late 2019 to 2027 the rate rose 1.50
times [DERIVED], nominal: in 2026 dollars 2019's $5,000 is $6,515, so the real rise to 2026 is about 7%, 1% a year. None of this is projected past 2027 (S1 § 8 (f)).

## 2. The other rides

### 2.1 Aggregators' chartered rockets, 2027 to 2030

| Aggregator | Rocket | Mission | Date | Orbit | Price | Source |
|---|---|---|---|---|---|---|
| Exolaunch | Falcon 9 | Exo-1 | no earlier than late 2027 | not stated | not published | [Satellite Today, 2026-05-26](https://www.satellitetoday.com/launch/2026/05/26/rideshare-providers-seops-and-exolaunch-buy-dedicated-falcon-9-missions/) |
| Exolaunch | Falcon 9 | Exo-2 | 2028 | not stated | not published | Satellite Today |
| SEOPS | Falcon 9 | Waymaker-1 (announced May 2026; "the previously announced SSO mission" in Payload's August account) | 2028 | SSO, "90% of available payload mass already contracted"; RIDE holds 1,000 kg on Waymaker-1 (Orbital Intel) | not published | [Payload, 2026-05-26](https://payloadspace.com/seops-will-start-waymaker-leo-rideshares-in-2028); Payload 2026-08-17; Orbital Intel |
| SEOPS | the Falcon 9 bought for Darkstar-1 (first planned for GTO in 2028) | a mid-inclination Waymaker flight, announced 2026-08-17, flying before the SSO one | 2028 | a mid-inclination LEO | not published | Payload 2026-08-17 |
| Portal Space Systems | Falcon 9 | its own flight, spare volume resold through Maverick Space Systems | 2028 | not stated | not published | Orbital Intel |
| SEOPS | Stoke Nova Block 2 | multi-launch rideshare in Waymaker | "as early as 2029" | not stated; Nova Block 2 is designed for 15 t to LEO, fully reusable | not published | Payload 2026-11-17 |
| SEOPS | Isar Spectrum | five dedicated launches | 2028 to 2030 | not stated | not published | [Wikipedia, Isar Aerospace](https://en.wikipedia.org/wiki/Isar_Aerospace) |
| Exolaunch | Starship | Starfall (return to Earth) | 2029 | LEO | not published | Satnews 2026-09-22 |

[FACT for the Falcon 9 charters (Satellite Today, Payload, Orbital Intel);
FACT-SS for the rest] Which Waymaker is which is this document's reading:
Payload's August article numbers neither, calls the SSO flight "previously
announced", and says the new mid-inclination flight repurposes the Falcon 9
bought for Darkstar-1 (GTO) and flies first; Orbital Intel puts RIDE's 1,000 kg
on Waymaker-1 without naming an orbit.

**Their prices.** None is published [UNKNOWN]. What the sellers say: SEOPS's
rides will likely cost more than SpaceX-run rideshares in the past; costs were
already rising before SEOPS took over; and a SEOPS executive expects "a more
honest, true-to-cost price on launch" (Payload, 2026-08-17) [FACT-SS]. SEOPS
quotes above SpaceX's list, case by case (Advanced Television, document 04)
[FACT-SS, excerpt]. Exolaunch charges a service margin on top of the launch
(New Space Economy, 2026-02-27) [FACT-SS].

**What bounds them** (measurement § 2) [DERIVED on ESTIMATE]. An aggregator
pays for a whole rocket and sells the kilograms it fills. At Falcon 9's 2026
list, $74M (document 04, § 2), the rocket alone comes to $5,692/kg if filled to
SSO (13,000 kg, an estimate) and $4,229/kg to LEO (17,500 kg, an estimate). To
match SpaceX's 2027 $7,500/kg it must sell 9,867 kg, 76% of the SSO estimate
(56% of the LEO), before its own margin, dispensers and integration; to match
$7,000/kg, 10,571 kg (81%). How full a Transporter flies is not found
(Transporter-18 carried 130 spacecraft, mass not given) [UNKNOWN], and a
charter may cost more than list: "those who can afford it are paying extra" for
the last Falcon 9 slots (Fortune, document 04) [FACT-SS]. So the aggregators'
prices most likely sit above $7,000 to $7,500/kg, as SEOPS says [ESTIMATE].

### 2.2 Bandwagon's price (document 04, open question 3)

$300,000 for up to 50 kg, $6,000/kg, in 2025 [FACT]: New Space Economy calls it
"the rate that held for early 2025 Bandwagon missions" (market analysis,
2026-02-27), and Next Spaceflight's Bandwagon-4 listing (launched 2025-11-02)
gives "as low as $300,000 per mission" for up to 50 kg to mid-inclination orbits
([Next Spaceflight](https://www.nextspaceflight.com/launches/details/7608)).
For 2026 the sources differ: SpaceNexus puts Transporter and Bandwagon both at
$7,000/kg with a 50 kg minimum [FACT-SS], while Orbital Intel and New Space
Economy (2026-02-27) say SpaceX lists mid-inclination rates as available upon
inquiry, unpublished. The price above 50 kg, and any 2027 or later Bandwagon
price, are [UNKNOWN].

### 2.3 ISRO's PSLV and SSLV

No published rideshare price. ISRO's PSLV prices secondary payloads generally
above Transporter's rate (New Space Economy, 2026-02-27) [FACT-SS]; NSIL,
Arianespace and ULA publish no secondary-payload price cards (Orbital Intel)
[FACT-SS]; NSIL's offers of spare PSLV capacity (300 kg on a September to
October 2025 SSO flight, per a search excerpt) are PDFs, not fetched. PSLV
flies rideshare rarely: in August 2024 Via Satellite noted PSLV and Vega's SSMS
had flown no rideshare since 2023 and 2020 [FACT-SS]. A dedicated PSLV costs Rs
130 to 200 crore, $14.0M to $21.5M at the rate (Wikipedia, in its own 2026
terms $18M to $27M), $7,990 to $12,293/kg for 1,750 kg to a 620 km SSO
[FACT-SS; DERIVED; a cost]; Wikipedia records stage failures on PSLV-C61 and
C62, its latest flights listed 2025-05-18 and 2026-01-12
([Wikipedia, PSLV](https://en.wikipedia.org/wiki/Polar_Satellite_Launch_Vehicle)).
SSLV: document 04, § 4, and section 3 below. SpaceQ expects ISRO, flying PSLV
and SSLV today, to take much of what SpaceX leaves [FACT-SS, a view].

### 2.4 Neutron's rideshare

**None announced** [UNKNOWN: a finding]. Rocket Lab sells Neutron as a whole
rocket: a $70M base price on Q3 2026 contracts (document 04; Payload,
2026-11-10, which mentions no rideshare). Its Kepler contract (2026-08-10) is a
dedicated Neutron no earlier than 2028 from Wallops, carrying several Kepler
satellites; Kepler had flown its first 33 satellites by rideshare, and the
contract "pushes Neutron's manifest toward full capacity through the end of the
decade" ([Rocket Lab, via Finviz](https://finviz.com/news/380119/rocket-lab-inks-neutron-launch-deal-with-kepler-communications))
[FACT-SS, the company]. NASA added Neutron to its VADR contract, which buys
dedicated and rideshare launches, in January 2025 (a search excerpt, not
fetched). SpaceQ calls Neutron the most credible new vehicle to absorb the
demand SpaceX leaves [FACT-SS, a view]. What a Neutron would cost an aggregator
(measurement § 2) [DERIVED on ESTIMATE]: $5,385/kg filled to LEO (13,000 kg,
Rocket Lab's figure, `research/rocket_lab/neutron/neutron_specs.md`) and $6,667
to $8,235/kg filled to SSO (8,500 to 10,500 kg, the repository's working
estimate from `research/rocket_lab/neutron/payload_and_block_upgrade.md`, as
`research/rocket_lab/neutron/neutron_specs.md` cites it), about SpaceX's rideshare price before any margin
or part-fill. So a Neutron rideshare, if one came, would likely price above
$7,000/kg, and its manifest leaves little room before 2030.

### 2.5 Other rides

- **Vega-C's SSMS and Ariane 6:** no published secondary price (Orbital Intel;
  SpaceNexus) [FACT-SS]; no Vega rideshare since 2020 (Via Satellite, 2024).
  Avio's commercial chief said of SpaceX's $6,000/kg: "They do it at a loss."
  (New Space Economy, 2026-02-27) [FACT-SS, a view].
- **China's medium rockets:** Kinetica-2 at about CNY 30,000/kg, $4,498/kg at the
  rate (document 04, § 4, from SCMP; CAS Space's finance chief gave the same
  figure as a projection, Yicai 2025-10-23) [FACT-SS]; 8,000 kg to a 500 km SSO,
  debut 2026-03-30, reuse tests later in 2026 ([Satnews, 2026-04-02](https://satnews.com/2026/04/02/cas-space-successfully-launches-kinetica-2-aiming-for-global-cost-leadership/)).
  Satnews puts the global commercial standard for medium lift at about $7,000 to
  $11,000/kg [FACT-SS]. Who may fly on Chinese rockets is outside this document
  (document 04, § 4 carries Tech Times's due-diligence caveat).

## 3. Small and medium launchers, 2029 to 2035

**No launcher publishes a price for 2029 to 2035** [UNKNOWN]. The anchors are
the latest figures: 2026 prices, an index's figures, targets for rockets not
yet in service, and costs. The index is Erik Kulu's NewSpace Index (its
launcher table's graphs updated 2026-07-31; Isar's page 2026-07-18), one
source for most rows ([NewSpace Index, launchers](https://www.newspace.im/launchers.html)).
A kilogram is a full rocket's price over its SSO payload (measurement § 3):

| Rocket (country) | Status, December 2026 | Price a launch | Kind | SSO payload | A kilogram to SSO, full |
|---|---|---|---|---|---|
| Electron (US, NZ) | flying; 101 flights to 2026-11-27 (document 01) | $8.7M (document 01's measure; the index lists $7.5M) | revenue per launch | 200 kg, 500 km | $43,500 |
| Firefly Alpha (US) | 7 flights: 3 successes, 2 failures, 2 partial; last 2026-03-12 (a success) | $15M to $17.6M | published (Wikipedia; index $15M) | 630 kg, 500 km | $23,810 to $27,937 |
| Isar Spectrum (Germany) | debut failed 2025-03-30; reached orbit 2026-09-05; first commercial launch window from 2026-11-26 to 2027-02-17 | $10M (the FT, via the index) | an index's figure | 700 kg | $14,286 |
| RFA One (Germany, from Shetland) | not flown; pad fire 2024-08-19; maiden launch slipped into 2027 | EUR 3M (2021 announcement), $3.25M (the $6,505); the index $3.6M (the $7,200 and the $36,000 at 100 kg) | target | 500 kg, 500 km (ESA, Aug 2026; the index); Wikipedia says 1,300 kg | $6,505 to $7,200 |
| PLD Miura 5 (Spain) | not flown; inaugural test pending on 2026-11-18; no date for the second | none found | [UNKNOWN] | 540 kg (450 kg to 500 km) | [UNKNOWN] |
| MaiaSpace Maia (France) | not flown; first launch April 2027 (European Spaceflight, by excerpt) or late 2027 (document 04) | none found | [UNKNOWN] | 500 kg (Wikipedia; the index 1,500 kg) | [UNKNOWN] |
| Gilmour Eris (Australia) | 1 flight, failed 2025-07-29 (UTC); second "NET Q1 2027" | $7M (the index) | target | 215 kg (the index; orbit not named) | $32,558 |
| Astra Rocket 4 (US) | not flown; "NET Q1 2027"; a DoD contract of up to $44M | $5M (the index) | target | 350 kg, 500 km | $14,286 |
| Vega-C (Europe) | 8 launches, 7 successes; last 2026-09-15; Vega E in 2027 | EUR 48M (2022), $52.0M | published, 2022 | 2,250 kg, 500 km polar | $23,127 |
| Ceres-1 (China) | 24 launches, 22 successes; last 2026-10-21 (document 04) | $4.5M | published (Wikipedia; the index) | 300 kg, 500 km | $15,000 |
| Kinetica-1 (China) | 17 launches, 16 successes; last 2026-12-01, its first from sea | CNY 50,000/kg (CAS Space's finance chief, Oct 2025) | the maker's stated cost a kilogram, orbit not given | 1,500 kg, 500 km | $7,496 as stated (not a full-rocket SSO figure; in no range) |
| Zhuque-2E (China) | Zhuque-2 family 10 launches, 8 successes; last 2026-10-14 (2E) | none found | [UNKNOWN] | 1,500 kg (infobox; its text says 4,000 kg) | [UNKNOWN] |
| SSLV (India) | 3 flights, 2 successes; last 2024-08-16; moving to HAL (document 04) | $4.2M (the index); cost Rs 30 to 35 crore | an index's figure; a cost | 300 kg | $14,000 ($10,756 to $12,549 at cost) |

Sources by row: Electron, document 01 and the catalog; [Firefly Alpha](https://en.wikipedia.org/wiki/Firefly_Alpha);
[Isar Aerospace](https://en.wikipedia.org/wiki/Isar_Aerospace) and [the
index's Isar page](https://www.newspace.im/launchers/isar-aerospace);
[RFA One](https://en.wikipedia.org/wiki/RFA_One); [Miura 5](https://en.wikipedia.org/wiki/Miura_5)
and [Satnews, 2026-11-18](https://satnews.com/2026/11/18/pld-space-signs-first-commercial-miura-5-launch-contract-with-mitsubishi-electric/);
[MaiaSpace](https://en.wikipedia.org/wiki/MaiaSpace); [Eris](https://en.wikipedia.org/wiki/Eris_(rocket))
and [Space Launch Now, Eris flight two](https://spacelaunchnow.app/launch/eris-1-flight-two);
[Astra](https://en.wikipedia.org/wiki/Astra_Space) and [Space Launch Now, Rocket
4](https://spacelaunchnow.app/launch/astra-rocket-4-maiden-flight); [Vega-C](https://en.wikipedia.org/wiki/Vega-C);
Ceres-1, document 04; [Kinetica-1 (Lijian-1)](https://en.wikipedia.org/wiki/Lijian-1)
and [Yicai, 2025-10-23](https://www.yicaiglobal.com/news/chinas-commercial-rocket-launch-costs-to-likely-near-those-of-spacex-in-2026);
[Zhuque-2](https://en.wikipedia.org/wiki/Zhuque-2); SSLV, document 04 and the
index. [FACT-SS for most prices and payloads; FACT where two sources agree
(Alpha, Ceres-1, Electron); DERIVED for every kilogram figure]

Notes on the table:

- **Kinds differ.** Electron's figure is revenue per launch; Spectrum's and the
  SSLV's an index's; RFA One's, Eris's and Rocket 4's are targets for rockets
  not in service; Kinetica-1's a stated cost a kilogram (Yicai's own conversion,
  $6,900/kg at the late-2025 rate); the SSLV's Rs 30 to 35 crore a cost. Vega-C's
  EUR 48M is a 2022 price at a 2026 rate.
- **China, more widely.** A satellite maker's executive put a Chinese
  commercial launch at about CNY 150,000/kg, $22,488 at the rate (Yicai's own
  $20,900), naming no rocket ([Yicai, 2025-08-21](https://www.yicaiglobal.com/news/chinas-commercial-space-industry-is-facing-bottlenecks-insiders-say))
  [FACT-SS]. A search summary tied this figure to Zhuque-2E; the article does
  not, so it stays unattributed.
- **Firefly Alpha's plans** (Wikipedia): 15 launches for Lockheed Martin through
  2029, three for L3Harris, NOAA's first NEON satellite in Q1 2027, Esrange from
  2028; Wikipedia notes the effect of a test explosion on cadence was still
  being evaluated.
- **LEO figures** are each rocket's published maximum at its own altitude and
  inclination, so they compare only loosely with a mid-inclination rideshare:
  Spectrum $10,000/kg (1,000 kg), Alpha $14,563 to $17,087 (1,030 kg), Ceres-1
  $11,250 (400 kg), Rocket 4 $9,091 (550 kg to 300 km), SSLV $8,400 (500 kg to
  500 km at 35 to 55 degrees) (measurement § 3); Kinetica-1's stated cost names
  no orbit.
- **A lone satellite pays the whole rocket.** At 100 kg: RFA One's target
  $36,000/kg (on the index's $3.6M), SSLV $42,000, Ceres-1 $45,000, Rocket 4 $50,000, Eris $70,000,
  Electron $87,000, Spectrum $100,000, Alpha $176,000
  (measurement § 3). Dedicated small launch is priced per launch, which is why
  small satellites share rides.
- **What the low per-kilogram figures need.** The figures near rideshare's price
  are a target and a stated cost on rockets carrying 500 to 1,500 kg (RFA One's
  $6,505 (on EUR 3M = $3.25M) to $7,200 (on the index's $3.6M); Kinetica-1's $7,496); at 200 kg the same price a kilogram
  would need a launch of about $1.4M to $1.5M [DERIVED: 200 x $7,000 to
  $7,500], the parity price S1 names for Electron.

## 4. Tug prices

No tug company publishes a current price list.

| Tug | Published price | Status, December 2026 | Source |
|---|---|---|---|
| D-Orbit ION (Italy) | none; negotiated contract by contract | 26 commercial ION missions; three on Transporter-18 | document 04, § 3 (Sacra); a search found no list |
| Exotrail spacevan (France) | none found | spacevan 002 flew on Transporter-16 (early 2026); a GEO spacevan on Ariane 6; spacedrop GEO demonstration late 2028 (search excerpts) | search excerpts only |
| Momentus Vigoride (US) | "roughly $15,000 per kg depending on the exact customer specifications" (year and whether the ride is included not stated); a 2020 Vigoride Extended quote of $4.8M for 300 kg from LEO to GTO, $16,000/kg | Vigoride 7 launched 2026-03-30 with 10 hosted payloads; Vigoride 8 planned for 2027 (three payloads) | [Wikipedia, Vigoride](https://en.wikipedia.org/wiki/Vigoride); SpaceNews (2020), by excerpt; Momentus's 10-Q |
| Impulse Space Mira (US) | none public; $28M for two Mira vehicles for the Space Force, a purchase, not a ride price | flying government missions | document 04, § 3 |
| Launcher Orbiter (US) | historical: $8,000 to $25,000/kg with the ride, up to 500 m/s, 400 kg | **not on sale on Launcher's site:** the current page shows only the E-2 engine, notes Vast's acquisition in February 2023, and does not mention Orbiter | document 04, § 3; [Launcher](https://www.launcherspace.com/) |

[FACT-SS each] With a 2027 ride (measurement § 4): a 100 kg satellite pays
$800,000 to $2.5M on Orbiter's historical list; on Momentus's figure, $1.5M if
it includes the ride or $2.25M ($22,500/kg) if it is added to SpaceX's $7,500/kg
[DERIVED]. Physics bounds the reach (document 04, § 3: 500 m/s buys 3.8 degrees,
an hour of SSO local time 140 to 289 days of drift). Tugs ride on rideshare
(Sacra, document 04), so after 2028 they ride aggregators' rockets or others
(Exotrail on Ariane 6 and, by a search excerpt, on Isar's Spectrum); their
2029 to 2035 price is [UNKNOWN].

## 5. The benchmark, as ranges

What a small satellite pays a kilogram, by kind of ride, from the anchors above
(measurement § 5). Each cell gives the latest dated anchors and their kind;
2029 to 2035 stands beside them, never projected.

| Kind of ride | To SSO | To a mid-inclination LEO | 2029 to 2035 |
|---|---|---|---|
| SpaceX rideshare (Transporter, Bandwagon) | $7,000 (2026) to $7,500 (2027) [FACT] | $6,000 (2025) to $7,000 (2026, one source) | [UNKNOWN]: bookings reported closed past late 2028; no SpaceX price or slot published |
| Aggregator's seat on a chartered rocket | none published; above SpaceX's past prices, per SEOPS [ESTIMATE]; the rocket alone, full: Falcon 9 $5,692, Neutron $6,667 to $8,235 [DERIVED on ESTIMATE] | none published; the rocket alone, full: Falcon 9 $4,229, Neutron $5,385 | [UNKNOWN] prices; supply named: SEOPS on Stoke Nova from 2029 and on Spectrum to 2030; Exolaunch on Starship (Starfall, 2029) |
| Dedicated small launcher, full rocket | Western flying $14,286 (Spectrum) to $43,500 (Electron); Ceres-1 $15,000; SSLV $14,000; not yet in service $6,505 (RFA One, a 2021 target, on EUR 3M = $3.25M) to $32,558 (Eris); Kinetica-1's stated cost $7,496 (orbit not given) [DERIVED on FACT-SS] | published maxima at differing orbits: flying $8,400 (SSLV) to $17,087 (Alpha); not yet in service $2,033 (RFA One's target) to $23,333 (Eris); Electron $31,522 to $32,830 at 45 degrees (a working orbit) | [UNKNOWN] prices; the anchors are 2026's |
| A lone satellite on a dedicated small launcher | at 100 kg: $36,000 (RFA One's target, on the index's $3.6M) to $176,000 (Alpha); Electron $87,000 | the same prices over the satellite's mass | [UNKNOWN] |
| Medium rocket sold whole | Vega-C $23,127 (2022 price); PSLV $7,990 to $12,293 (a cost) | PSLV $3,680 to $5,661 (200 km, a cost) | [UNKNOWN] |
| Rideshare with a tug | $8,000 to $25,000 (historical list, no longer on sale); Momentus about $15,000 | the same list (it names no orbit) | [UNKNOWN]: tugs ride on rideshare |

**Reading.** The investor's "where Falcon is right now on rideshare" is
$7,000/kg to SSO (2026), with $7,500 the last published price (2027). Past 2028
no SpaceX rideshare price exists, and the evidence points to three rides in its
place: an aggregator's seat on a chartered medium rocket, priced above SpaceX's
past rideshare by the sellers' own account, on rockets that cost about $5,700
(Falcon 9) to $8,200 (Neutron) a kilogram when full; a dedicated small launcher,
$14,286 to $43,500 a kilogram for the Western rockets flying (1.9 to 5.8 times
$7,500), with a 2021 target (RFA One) and a stated cost with no orbit
(Kinetica-1) near $6,500 to $7,500 on rockets carrying 500 to 1,500 kg; or a tug on one of those rides, $8,000 to $25,000.
So the comparison at the modeled cadences is with a range, not one price, and
its rideshare end is unpublished. Which end the comparison uses is the
investor's to set; this document gives the grounded range.

## 6. From lint 1

What lint 1 asked of this document (its sections 1.4, 3.2 and gap 6), applied:

- **Electron's price basis.** $8.7M, document 01's measure (revenue per launch,
  9M 2026), not document 04's $8.4M "commonly cited". Document 04 (its fix 7
  note) and M5's output (section 3b: "Electron at $8,700,000") already carry
  $8.7M as of this writing, so the 8.7 / 8.4 = 1.036 scaling is already in them;
  this document computes from $8.7M directly.
- **The payload basis.** 200 kg to a 500 km SSO; 270 to 282 kg to a working 500 km
  LEO at Mahia's 39 degrees; 265 to 276 kg at Bandwagon's 45 degrees, S1 § 8
  (e)'s 31 m/s at its two exchange ratios [DERIVED on ESTIMATE] (measurement § 6).
- **Electron a kilogram, at $8.7M.** SSO $43,500; LEO $30,851 to $32,222 (39
  degrees), $31,522 to $32,830 (45 degrees). Document 04's "$29,000 LEO" (Key
  figures; § 3b) and M5's section 3b divide by the 300 kg, likely a maximum to a
  low orbit [ESTIMATE]; on the working orbit the figure is 6 to 11% higher.
- **Electron against the benchmark** (measurement § 6) [DERIVED]:

| Electron | Against | Ratio |
|---|---|---|
| today, $43,500/kg to SSO | SpaceX rideshare, $7,000 (2026) and $7,500 (2027) | 6.21 and 5.80 |
| today, $31,522 to $32,830/kg at 45 degrees | Bandwagon, $7,000 (2026) and $6,000 (2025) | 4.50 to 5.47 |
| at scale, central, today's margin, $20,646 to $26,944/kg to SSO (M6: the fit on the nominal record, projected in 2026 dollars; M6's section 5: 400 a year after 10 years, 200 a year after 5) | SpaceX rideshare, $7,000 to $7,500 | 2.75 to 3.85 |
| the same | Western small launchers flying, $14,286 to $43,500 | 0.47 to 1.89 |
| the same | Western small launchers not in service, $6,505 to $32,558 | 0.63 to 4.14 |
| the same | Ceres-1, $15,000 | 1.38 to 1.80 |
| the same | Kinetica-1's stated cost, $7,496 (orbit not given) | 2.75 to 3.59 |
| the same | Falcon 9 full to SSO, the rocket alone, $5,692 | 3.63 to 4.73 |
| at scale, LEO (M6, 39 degrees), $14,618 to $19,957/kg | Bandwagon, $7,000 (2026) and $6,000 (2025) | 2.09 to 3.33 |

On S2's deflated central (M13 § 6.2) the same span, $15,536 to $21,009/kg, is 2.07 to 3.00 times SpaceX's last prices, 0.36 to 1.47 times the Western range here and 0.56 to 1.50 times the dedicated launchers flying with Electron aside ($14,000 to $27,937); the figures above are the nominal reading.


  M6's own ratios are 2.95 to 3.85 against $7,000 and 2.75 to 3.59 against
  $7,500 (S1 rounds them to 2.9 to 3.8). M6 gives today's LEO as $30,801 to
  $32,219/kg on unrounded masses; the $30,851 to $32,222 here is S1's rounded
  270 to 282 kg.
- **Tug prices** (lint 1's gap 6): section 4.

## Against the wiki and the repository's research

1. **Document 04, § 1 and open question 4** (2023 to 2025 unsettled; "the dated
   points say $6,500 held"): two dated sources put 2024 at $6,000 (Via
   Satellite, 2024-08-21; New Space Economy, 2026-02-27), so 2024 to 2027 runs
   $6,000, $6,500, $7,000, $7,500; only March 2023 (Payload's $6,500) stays
   unsettled.
2. **Document 04, 2027 price [FACT-SS]:** now two publishers (SpaceNexus,
   fetched); [FACT], medium confidence.
3. **Document 04, Bandwagon [UNKNOWN]:** $300,000 for 50 kg in 2025 [FACT]; 2026
   disputed.
4. **Document 04 and S1 § 1, "three reports" of the freeze:** five reports now
   (three fetched), and by one secondary site's account SpaceX's own page and
   user's guide (August to October 2026) show no cutoff; the red flag stands as
   reported, unconfirmed by SpaceX.
5. **Document 04, § 3, whether Launcher's list still sells [UNKNOWN]:** not on
   Launcher's current site.
6. **Document 04, § 4:** Gilmour's second flight and Astra's Rocket 4 [UNKNOWN]
   are both unflown, no earlier than Q1 2027; Kinetica-1 has moved on from 15
   flights to 17 (16 successes); Zhuque-2 is now 10 launches, 8 successes, the
   2E active; RFA One's maiden flight is in 2027.
7. **Document 04, § 4, SSLV at $10,700 to $12,300/kg at cost:** $10,756 to
   $12,549 here, a different exchange rate only.
8. **Document 04's Key figures and M5's section 3b, "$29,000 LEO":** the 300 kg
   division (section 6).
9. **The repository:** `research/rocket_lab/neutron/neutron_specs.md`, § 7 ("SSO
   rideshare from $300k/50 kg") and `research/rocket_lab/neutron/launch_cost_economics.md`,
   § 6 ("Falcon 9 rideshare price ~$6,000/kg") hold 2024's price, now dated by
   two sources; 2026's is $350,000 and $7,000 (document 04 noted both).
10. **Settled:** document 01 § 3 confirms $9.2M for H1 2026 from the Q2 2026 10-Q; H1 against nine months, both stand.
11. **NewSpace Index lists Electron at $7.5M**, an older list price; document
    01's $8.7M stands for this study.

## Sources

Fetched and quoted (as of the date given):

- [Satellite Today, 2026-05-26: SEOPS and Exolaunch buy dedicated Falcon 9 missions](https://www.satellitetoday.com/launch/2026/05/26/rideshare-providers-seops-and-exolaunch-buy-dedicated-falcon-9-missions/)
- [Payload, 2026-05-26: SEOPS will start Waymaker LEO rideshares in 2028](https://payloadspace.com/seops-will-start-waymaker-leo-rideshares-in-2028)
- [Payload, 2026-08-17: SEOPS doubles down on Waymaker](https://payloadspace.com/seops-doubles-down-on-waymaker-dedicated-rideshare-program/)
- [Payload, 2026-11-10: Rocket Lab ups Neutron's price](https://payloadspace.com/rocket-lab-ups-neutron-launch-price-ahead-of-27-debut/)
- [Payload, 2026-11-17: SEOPS signs a rideshare deal with Stoke](https://payloadspace.com/seops-signs-rideshare-deal-with-stoke/)
- [Payload, 2023-03-01: SpaceX increases rideshare prices](https://payloadspace.com/spacex-increases-rideshare-prices/)
- [Satnews, 2026-09-22: Exolaunch's Starship mission for Starfall](https://satnews.com/2026/09/22/exolaunch-contracts-dedicated-spacex-starship-mission-for-2029-starfall-return-to-earth-program/)
- [Satnews, 2026-04-02: Kinetica-2's launch](https://satnews.com/2026/04/02/cas-space-successfully-launches-kinetica-2-aiming-for-global-cost-leadership/)
- [Satnews, 2026-11-18: PLD's first commercial Miura 5 contract](https://satnews.com/2026/11/18/pld-space-signs-first-commercial-miura-5-launch-contract-with-mitsubishi-electric/)
- [Via Satellite, 2024-08-21: five years of SpaceX rideshare](https://www.satellitetoday.com/opinion/2024/08/23/5-years-of-spacex-rideshare-missions-the-spoils-of-monopoly/)
- [New Space Economy, 2026-02-27: satellite ridesharing market analysis 2026](https://newspaceeconomy.ca/2026/02/27/satellite-ridesharing-market-analysis-2026/)
- [New Space Economy, 2026-02-27: SpaceX rideshare pricing](https://newspaceeconomy.ca/?p=190103) (document 04's source, re-read)
- [Next Spaceflight: Bandwagon-4](https://www.nextspaceflight.com/launches/details/7608)
- [SpaceNexus: launch cost comparison guide, data as of 2026-10-11](https://spacenexus.us/guide/space-launch-cost-comparison.md)
- [SpaceNexus: Falcon 9 rideshare listing](https://spacenexus.us/marketplace/listings/falcon-9-rideshare-transporter-program-mlh3vnll)
- [SpaceQ, 2026-08-06: SpaceX's rideshare freeze](https://spaceq.ca/spacexs-rideshare-freeze-what-it-means-for-the-smallsat-market-and-canada/)
- [Orbital Intel: SpaceX rideshare explained (latest dated reference 2026-10-02)](https://www.orbitalintel.org/launch/spacex-rideshare-program-explained/)
- [Momentus 10-Q, filed 2026-11-20 (sec.gov)](https://www.sec.gov/Archives/edgar/data/1781162/000162828026075311/mnts-20260930.htm)
- [EDGAR full-text search: "Starship" and "rideshare", 2026](https://efts.sec.gov/LATEST/search-index?q=%22Starship%22%20%22rideshare%22&dateRange=custom&startdt=2026-01-01&enddt=2026-12-08&forms=10-Q,10-K,8-K,S-1,424B4); [the same for Momentus, "rideshare" and "2028"](https://efts.sec.gov/LATEST/search-index?q=%22rideshare%22%20%222028%22&forms=10-Q,10-K&dateRange=custom&startdt=2026-01-01&enddt=2026-12-08&entityName=Momentus)
- [Rocket Lab, 2026-08-10: the Kepler Neutron launch (Finviz mirror)](https://finviz.com/news/380119/rocket-lab-inks-neutron-launch-deal-with-kepler-communications)
- [Yicai, 2025-10-23: Chinese launch costs near SpaceX's](https://www.yicaiglobal.com/news/chinas-commercial-rocket-launch-costs-to-likely-near-those-of-spacex-in-2026)
- [Yicai, 2025-08-21: bottlenecks in China's commercial space](https://www.yicaiglobal.com/news/chinas-commercial-space-industry-is-facing-bottlenecks-insiders-say)
- [Federal Reserve H.10, released 2026-12-07](https://www.federalreserve.gov/releases/h10/current/default.htm)
- [NewSpace Index: small launchers](https://www.newspace.im/launchers.html); [NewSpace Index: Isar Aerospace (modified 2026-07-18)](https://www.newspace.im/launchers/isar-aerospace)
- [Space Launch Now: Eris flight two](https://spacelaunchnow.app/launch/eris-1-flight-two); [Space Launch Now: Astra Rocket 4 maiden flight](https://spacelaunchnow.app/launch/astra-rocket-4-maiden-flight)
- [Launcher (a Vast company)](https://www.launcherspace.com/)
- Wikipedia: [Isar Aerospace](https://en.wikipedia.org/wiki/Isar_Aerospace); [RFA One](https://en.wikipedia.org/wiki/RFA_One); [Miura 5](https://en.wikipedia.org/wiki/Miura_5); [MaiaSpace](https://en.wikipedia.org/wiki/MaiaSpace); [Eris (rocket)](https://en.wikipedia.org/wiki/Eris_(rocket)); [Astra Space](https://en.wikipedia.org/wiki/Astra_Space); [Firefly Alpha](https://en.wikipedia.org/wiki/Firefly_Alpha); [Vega-C](https://en.wikipedia.org/wiki/Vega-C); [Lijian-1 (Kinetica-1)](https://en.wikipedia.org/wiki/Lijian-1); [Zhuque-2](https://en.wikipedia.org/wiki/Zhuque-2); [PSLV](https://en.wikipedia.org/wiki/Polar_Satellite_Launch_Vehicle); [Vigoride](https://en.wikipedia.org/wiki/Vigoride)

Cited from a search engine's excerpt only (not fetched):

- [Advanced Television, 2026-11-24: SpaceX shifts to a wholesale rideshare model](https://www.advanced-television.com/?p=296379) (document 04's source; HTTP 403)
- The Wall Street Journal, 2026-09-21, as Orbital Intel reports it (no URL found)
- SpaceNews (2020) on Momentus's Vigoride prices; the article's URL was not established (spacenews.com refuses fetches)
- European Spaceflight on MaiaSpace's April 2027 launch, through a search summary (no URL)
- NASA adding Neutron to VADR (January 2025): [Benzinga](https://www.benzinga.com/25/01/42907180/rocket-lab-expands-nasa-partnership-with-neutron-under-vadr-contract)
- Exotrail's spacevan 002 and later missions: [Satnews, 2026-05-14](https://satnews.com/2026/05/14/exotrail-confirms-successful-deployment-of-nasa-funded-aepex-cubesat-via-spacevan-002/)
- NSIL's PSLV opportunity notices (PDFs on nsilindia.co.in, never fetched)

Tried and refused (no number taken from them): the Wayback Machine
(`web.archive.org`, refused by the fetch tool); SpaceX's S-1 and 424B4 on
sec.gov (each over the tool's 10 MB limit:
[S-1](https://www.sec.gov/Archives/edgar/data/1181412/000162828026036936/spaceexplorationtechnologi.htm),
[424B4](https://www.sec.gov/Archives/edgar/data/1181412/000162828026042639/spaceexplorationtechnologi.htm));
`new.spacex.com/rideshare` (HTTP 522); ctol.digital on Isar (HTTP 403);
`www2.yicaiglobal.com` (no such host; the main domain served); NSIL's
`node/746` (HTTP 404); Wikipedia's `Kinetica-1` title (404; `Lijian-1` served)
and `Spectrum (rocket)` (a disambiguation page).

The wiki and the repository (by path): `research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md`
(Summary, § 1 to § 5, open questions); `research/rocket_lab/electron/scale/synthesis/wave_1_synthesis.md`
(§ 1, § 8 (e), (f)); `research/rocket_lab/electron/scale/measurements/rideshare_and_alternatives_12_08.txt`
(M5); `research/rocket_lab/electron/scale/measurements/tier_arithmetic_w1_12_08.txt` (M6, § 5);
`research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md` (through the
catalog); `research/rocket_lab/neutron/neutron_specs.md` (payload rows, the
cross-reference to `research/rocket_lab/neutron/payload_and_block_upgrade.md`).

## Open questions and uncertainties

1. **SpaceX's own words.** Its S-1 (2026-05-20) and 424B4 (2026-06-12) contain
   "Starship" and "rideshare" but exceed the fetch tool's 10 MB limit. Settled by
   reading their launch sections: the investor by hand, or a researcher allowed a text
   search of the filing without saving it (a download, the investor's call).
   Momentus's 10-Q (2026-11-20) holds both words in a part the sec.gov rendering
   does not reach; boardroomalpha.com may render it.
2. **The freeze.** Five reports against SpaceX's silence, its live booking page
   and its user's guide v11. Whether any slot past 2028 is bookable is
   [UNKNOWN]; `rideshare.spacex.com` is JavaScript-only (wave 1).
3. **Every post-2028 price:** aggregators (Exolaunch, SEOPS, Portal), Stoke Nova,
   a Neutron rideshare, Starship. SEOPS says higher than SpaceX's past prices.
4. **March 2023.** Payload's $6,500 against 2024's $6,000; a dated copy of
   SpaceX's page settles it, and the Wayback Machine is closed to the fetch tool.
5. **Bandwagon** in 2026 and its price above 50 kg; whether 2027's $7,500 covers
   Bandwagon too.
6. **How full a Transporter flies,** which places an aggregator's break-even
   (9,867 kg at $7,500/kg on a $74M Falcon 9); and what a charter costs against
   the $74M list.
7. **Launcher prices.** None found for Miura 5, Maia, Zhuque-2E or Stoke Nova;
   Kinetica-1's is a stated cost a kilogram; RFA One's payload (500 against 1,300
   kg) moves its figure 2.6 times; most rows are the index's single figures, and
   three are targets for rockets not yet in service.
8. **Tugs.** D-Orbit, Exotrail and Impulse publish nothing; Momentus's $15,000/kg
   has no year or scope.
9. **PSLV rideshare price;** NSIL's notices are PDFs.
10. **Chinese figures:** cost or price, and who may buy them.
11. **Searches.** 21 of a cap of about 25 were used, one in extended mode. Not searched: Exolaunch's
    and D-Orbit's per-kilogram quotes beyond the above; Impulse's Helios; Vega-C's
    current price and SSMS; Rocket 4's and Eris's sources behind the index;
    Zhuque-2E's and Zhuque-3's prices; Relativity's Terran R or Firefly's Eclipse
    as rideshare carriers; Kuiper or Starlink demand on aggregators' rockets.

## Terms

- **Waymaker, Darkstar**: SEOPS's rideshare programs on rockets it charters, to
  LEO and SSO, and to GTO.
- **Exo-1, Exo-2**: Exolaunch's two chartered Falcon 9 rideshare missions.
- **Starfall**: a return-to-Earth microgravity service; Exolaunch's whole-bay
  Starship mission for it is set for 2029.
- **Nova Block 2**: Stoke Space's fully reusable medium rocket, designed for 15 t
  to LEO, expected from 2029.
- **Portal Space Systems, Maverick Space Systems**: a US spacecraft maker that
  bought a whole Falcon 9 for 2028, and the integrator reselling its spare
  volume.
- **RIDE**: a French mission-management firm holding 1,000 kg on Waymaker-1.
- **Rideshare Payload User's Guide**: SpaceX's technical guide for rideshare
  payloads (v11, 2026-08-15).
- **S-1, 424B4**: an SEC registration statement; the final prospectus.
- **EDGAR full-text search**: the SEC's search over the text of filings.
- **H.10**: the Federal Reserve's release of foreign exchange rates.
- **VADR**: NASA's Venture-class Acquisition of Dedicated and Rideshare launch
  contract.
- **NewSpace Index**: Erik Kulu's online database of small launchers and
  constellations.
- **SpaceNexus, Orbital Intel**: online space-market sites whose pages this
  document quotes.
- **Lijian-1, Lijian-2**: Chinese names of CAS Space's Kinetica-1 and Kinetica-2.
- **Zhuque-2E**: LandSpace's enhanced Zhuque-2.
- **Vega E, SSMS**: Avio's next Vega; Vega's Small Spacecraft Mission Service,
  its rideshare dispenser.
- **NEON**: NOAA's Near Earth Orbit Network.
- **IOD**: in-orbit demonstration.
- **OSV**: orbital service vehicle, Momentus's term for Vigoride.
- **spacedrop**: Exotrail's planned GEO delivery service.
- **E-2**: Launcher's liquid rocket engine.
- **Full rocket, lone satellite, the rocket alone**: a rocket's price over its
  full payload; one satellite paying the whole price; a chartered rocket's price
  over the mass sold, before an aggregator's margin.
- **Break-even mass**: the mass an aggregator must sell to match a price a
  kilogram.
- **Crore**: ten million rupees.
