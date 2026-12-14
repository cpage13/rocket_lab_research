# The Coverage Simulation: How Many Satellites a Walker Shell Needs Over the Populated Band

Noted 2026-12-13 (the FCC letter review, on the investor's go of that day): the Iridium model now flies the investor's polar shell at 86.4 degrees, and its coverage floor is this simulation's polar column, 375, which was simulated for a 90 degree shell over the band within 55 degrees of latitude; the 340, rounded from the 53 degree column, stays the on-hold cellular family's default.

*A research record, landed 2026-11-16 from local research after a validation re-run (the research page's rule 8; the Iridium review's fix list, item B2). The simulation ran on 2026-06-23 and its full-phasing probe on 2026-07-11; both re-ran on 2026-11-16 with the same results. It is the basis of the Iridium model's 340-satellite coverage floor (COMM-727). Every number here is a derived estimate. No verdict.*

## Answer first

At the Iridium model's orbit (450 km, 53 degrees inclined, a 25 degree elevation mask), the simulation needs **341 satellites** (31 planes of 11) to cover 95 percent of the populated band at its worst instant, and **375** in a polar shell. Strict coverage, every grid point at every instant, needs **507**. A search of every phasing finds **320** passing the same grid, but the 320 fails when each point is weighted by its area (0.948 of the band at the worst instant), where the 341 holds (0.963). The investor rounded the 341 to the model's 340.

## The inputs, one line each

- **The shell:** a circular Walker constellation of P planes and S satellites a plane; Walker-Delta (planes spread over 360 degrees) below 80 degrees of inclination, Walker-Star (over 180 degrees) at or above it; the search screens the phasing F = P / 2, rounded down.
- **The footprint:** a ground point is covered when its Earth-central angle to a satellite is at most lambda = arccos(Re cos(eps) / (Re + h)) - eps (COMM-222), Re = 6,371 km; at 450 km and a 25 degree mask, lambda = 7.17 degrees, a 797 km radius.
- **The motion:** circular Kepler orbits (mu = 398,600 km^3/s^2, a 93.4 minute period at 450 km) over an Earth turning once in a sidereal day of 86,164 s.
- **The target:** the band from 55 degrees south to 55 degrees north, all longitudes, sampled as a 5 degree grid of 1,656 points; the band and the 95 percent target are argued in `dtc_coverage_geography.md` (COMM-386 to COMM-405).
- **The search:** every pair with P from 6 to 48 and S from 5 to 32, in order of P x S.

## The metric, one line

A shell passes when its worst instant over 1.5 orbital periods, stepped every 40 s, covers at least 95 percent of the grid points (strict: all of them), and it passes again stepped every 15 s over 2 periods for one of the phasings F = 0, P / 2 or P - 1; the floor is the smallest passing P x S.

## The table for the band

The populated band, all longitudes, within 55 degrees of the equator:

| Altitude | Inclination | Mask | 95 percent | Strict 100 percent |
|---|---|---|---|---|
| 350 km | 53 degrees | 25 degrees | 507 (39 x 13) | 1,240 (40 x 31) |
| 350 km | 90 degrees | 25 degrees | 580 (29 x 20) | 1,152 (48 x 24) |
| 350 km | 53 degrees | 10 degrees | 133 (19 x 7) | 243 (27 x 9) |
| 350 km | 90 degrees | 10 degrees | 162 (9 x 18) | 240 (10 x 24) |
| 450 km | 53 degrees | 25 degrees | **341 (31 x 11)** | 507 (39 x 13) |
| 450 km | 90 degrees | 25 degrees | 375 (15 x 25) | 576 (18 x 32) |
| 450 km | 53 degrees | 10 degrees | 102 (17 x 6) | 161 (23 x 7) |
| 450 km | 90 degrees | 10 degrees | 119 (7 x 17) | 180 (9 x 20) |
| 550 km | 53 degrees | 25 degrees | 243 (27 x 9) | 396 (36 x 11) |
| 550 km | 90 degrees | 25 degrees | 273 (13 x 21) | 408 (17 x 24) |
| 550 km | 53 degrees | 10 degrees | 75 (15 x 5) | 133 (19 x 7) |
| 550 km | 90 degrees | 10 degrees | 91 (7 x 13) | 140 (10 x 14) |

The 341's worst instant covers 0.967 of the grid; the 375's, 0.957. The same run also sized a US-and-Europe target, not used by the model.

## The Iridium check

On Iridium's own shell (780 km, 86.4 degrees, Walker-Star, 6 planes, an 8 degree mask, a global grid of 8 by 10 degrees, strict coverage), the simulation needs 78 satellites (6 planes of 13) against the 66 Iridium flies; its 6 planes of 11 cover 0.996 of the grid at the worst instant. So its strict column runs high on this case, about 18 percent (78 / 66 = 1.18), the conservative direction. The textbook polar streets-of-coverage rule on the same shell gives 66 (a central angle of 20.08 degrees, a street half-width of 11.81 degrees at 11 a plane, 1 + (180 - 2 x 11.81) / (20.08 + 11.81) = 5.90 planes, so 6).

## The full-phasing probe (2026-07-11): the 320 and its fail

The simulation's search screens one phasing per pair. The probe screens every integer phasing F from 0 to P - 1 for every pair up to the stated minimum: 8,247 phasings over 459 pairs for the band at 53 degrees. It finds no shell below 320, and the 320 passes: 32 planes of 10 at F = 17, its worst instant 0.9529 of the grid over 10 periods and 0.9571 on a 2.5 degree grid. Weighted by area (each point by the cosine of its latitude), the 320 covers 0.9480 at its worst instant, a fail. The 341 (31 planes of 11 at F = 15) covers 0.9625 by area, a pass, and holds at 0.9674 over 10 periods and 0.9677 on the 2.5 degree grid. The polar minimum stays 375 (four phasings pass at it).

## A check by area

One footprint at 450 km and a 25 degree mask covers 2 pi Re^2 (1 - cos 7.17 degrees) = 1.99 million km^2; the band covers 4 pi Re^2 sin 55 degrees = 418 million km^2. A perfect hexagonal cover would need about 418 x 1.209 / 1.99 = 254 footprints, and 341 lay down 1.63 times the band's area. The 95 percent floor sits above that bound and below the strict 507: the right order of magnitude.

## How it relates to the analytic note

[`leo_constellation_coverage_minimums.md`](leo_constellation_coverage_minimums.md) (COMM-209 to COMM-228) gives streets-of-coverage floors for 100 percent continuous coverage on full rings. Its band reads about 290 to 960 at 550 km and about 545 to 2,230 at 350 km (COMM-216), so about 960 to 2,230 at 450 km and a 25 degree mask. The simulation measures something looser, 95 percent of a sampled grid at the worst instant on a searched Walker pattern, and reads three to six times lower there; its own strict column at the same shell is 507. Its footprint matches the note's geometry exactly (350 km and 25 degrees: 5.78 degrees and 643 km; 550 km and 25 degrees: 8.46 degrees and 941 km), so the difference is the method and the metric, not the geometry.

## Limits, stated

- The metric is geographic, not population-weighted: every grid point counts the same, ocean or city.
- A 5 degree grid can hide a gap smaller than its spacing; the 2.5 degree check holds for the 341.
- Finite sampled periods (1.5 to 10) do not prove continuous operational availability.
- The search screens one phasing family, so its minimum is not proven optimal; the probe's 320 shows a smaller shell passes the stored grid, though not by area.
- Coverage only: one satellite in view above the mask, no capacity, no link budget, no multiple coverage.

## The validation re-run (2026-11-16)

Both scripts re-ran from byte-identical copies in a scratch folder (Python 3.14.5 and numpy 2.5.3; the June run used numpy 2.5.0). The simulation's table, footprints and Iridium check matched its June log line for line (174.5 s, 1.24 GB at peak). The probe's output matched its July record byte for byte (SHA-256 07b284c0...; 41.9 s), all nine of its proofs passing. The scripts and their logs stay local: `.agent/other/coverage_sim/` and `.agent/other/iridium_calculation_revalidation/` (local).

## Claims ledger

- **[COMM-727]** The project's coverage simulation needs 341 satellites (31 x 11) to cover 95 percent of a 5 degree grid of the band within 55 degrees of latitude, all longitudes, at the worst instant, at 450 km, 53 degrees and a 25 degree mask; 375 (15 x 25) in a polar shell; 507 (39 x 13) at strict 100 percent. A search of every integer phasing finds 320 (32 x 10) passing the same grid, which fails under equal-area weighting (0.948), where the 341 holds (0.963). On Iridium's own shell it needs 78 against the flown 66. [DERIVED] `derived_estimate`.
