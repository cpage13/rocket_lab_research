"""The tables the conclusion picks from, read from M13's output, on the investor's settings.

Run: python3 -I -B tables_12_08.py
Reads tier_arithmetic_w2_12_08.txt beside it (M13; read only) and writes tables_12_08.txt
beside it. Standard library only, no clock: a second run writes the same bytes. If a check fails,
it stops with an error and leaves its output as it was.

The investor's settings (2026-12-08): learning 15% a doubling on a $39M fixed pool (M13's pair
"$39M, 15%"), a $1.5M hardware floor and $100M a year of fixed costs at 200 and 400 a year (M13's
central; at 100 a year M13's rule interpolates, and the line under the tables gives that row on the
whole $100M), each launch rate after 10 years at that rate (24 a year: today). Every cost, price,
price per kilogram, margin, revenue, part of a launch's cost and LEO payload is parsed from M13's
printed lines, never retyped; the rest is arithmetic. The LEO is a 500 km circle at Bandwagon's 45 degrees, the plane it is set against.
"""

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
M13 = HERE / "tier_arithmetic_w2_12_08.txt"
OUT = HERE / "tables_12_08.txt"

SSO_KG = 200.0  # M13's checks; doc 03 section 6
RIDESHARE_2026 = 7000.0  # $/kg, SpaceX Transporter to SSO and Bandwagon to a 45-degree LEO (doc 07; Bandwagon one source)
CASES = [("24 (today)", 24, 0), ("100", 100, 10), ("200", 200, 10), ("400", 400, 10)]
ROW_61 = re.compile(r"^\s*\$39M, 15%\s+(\d+)/yr,\s+(\d+) y\s+([\d.]+)\s+([\d.]+)\s+([\d,]+)\s+([\d.]+)\s+([\d.]+)\s+([\d,]+)-([\d,]+)\s+([\d.]+)%\s*$")
ROW_9 = re.compile(r"^\s*(\d+)/yr,\s+(\d+) y\s+([\d.]+)\s+(-?[\d.]+)%\s+(-?[\d.]+)%\s+(-?[\d.]+)%\s+(-?[\d.]+)%\s+(-?[\d.]+)%\s*$")
LEO_45 = re.compile(r"^\s*payload, LEO at 45 degrees\s+([\d.]+) to ([\d.]+) kg\s")
WHOLE_POOL = re.compile(r"^\s*100/yr after 10 y on the whole \$(\d+)M pool, not the rule's \$([\d.]+)M \(deflated central\):"
                        r" cost ([\d.]+), price ([\d.]+); \$/kg SSO ([\d,]+) \(x([\d.]+)\);"
                        r" \$/kg LEO at 45 degrees ([\d,]+)-([\d,]+) \(x([\d.]+)-([\d.]+)\);"
                        r" price held: margin ([\d.]+%) on launch cost, R3 (-?[\d.]+%) \(2026 dollars\)$")
ROW_4 = re.compile(r"^\s*\$39M, 15%\s+(\d+)/yr,\s+(\d+) y\s+\d+\s+([\d.]+)\s+[\d.]+\s+([\d.]+)(f?)\s+([\d.]+)\s*$")
R3_A_LAUNCH = re.compile(r"^\s*R3\s+[\d.]+\s+[\d.]+\s+[\d.]+\s+([\d.]+) / ([\d.]+) / ([\d.]+) / ([\d.]+)\s")
ROW_66 = re.compile(r"^\s*deflated\s+(\d+)/yr\s+([\d.]+)\s+([\d.]+)\s*$")
CENT_M = 0.011  # $M: two figures each rounded to the cent can sum to a cent off their rounded total
REVENUE_B = 0.008  # $B: revenue printed to $10M, against a rate times a price rounded to the cent (400 x $0.005M)
HIS = (  # the investor's original analysis, section 4 tables (his tiers; never a source)
    ("Cost a launch, 100 a year", "$2.5M to $2.7M"),
    ("Cost a launch, 400 a year", "$1.0M to $1.5M"),
    ("Price per kg to SSO, 400 a year", "$12,500 (39% margin)"),
    ("Price per kg to LEO, 400 a year", "$8,300 (on 300 kg)"),
)

checks = []


def check(name, ok):
    checks.append((name, bool(ok)))


def num(s):
    return float(s.replace(",", ""))


lines = M13.read_text(encoding="utf-8").split("\n")
r61, r4, r66 = {}, {}, {}
leo = []
whole, r3_launch = [], []
for line in lines:
    m = ROW_61.match(line)
    if m:
        key = (int(m.group(1)), int(m.group(2)))
        check(f"M13 6.1 row {key} found once", key not in r61)
        r61[key] = dict(cost=num(m.group(3)), price=num(m.group(4)), sso=num(m.group(5)), x26=num(m.group(6)),
                        leo_lo=num(m.group(8)), leo_hi=num(m.group(9)), m_measures=m.group(10) + "%")
    m = LEO_45.match(line)
    if m:
        leo.append((num(m.group(1)), num(m.group(2))))
    m = WHOLE_POOL.match(line)
    if m:
        whole.append(m)
    m = ROW_4.match(line)
    if m:
        key = (int(m.group(1)), int(m.group(2)))
        check(f"M13 section 4 row {key} found once", key not in r4)
        r4[key] = dict(share=m.group(3), hardware=m.group(4), floor=m.group(5) == "f", cost=num(m.group(6)))
    m = R3_A_LAUNCH.match(line)
    if m:
        r3_launch.append(m.groups())
    m = ROW_66.match(line)
    if m:
        rate = int(m.group(1))
        check(f"M13 section 6.6 row {rate}/yr found once", rate not in r66)
        r66[rate] = dict(passed=m.group(2), held=m.group(3))
check("M13 section 1's 45-degree LEO payload found once", len(leo) == 1)
check("M13 section 3's 100-a-year row on the whole $100M pool found once", len(whole) == 1)
check("M13 section 9's rule R3 line found once", len(r3_launch) == 1)
R3_BY_RATE = dict(zip((24, 100, 200, 400), r3_launch[0], strict=True))
LEO_KG_LOW, LEO_KG_HIGH = leo[0]
w = whole[0]
LEO_LABEL = f"a 500 km LEO at Bandwagon's 45 degrees ({LEO_KG_LOW:.0f} to {LEO_KG_HIGH:.0f} kg)"
start = next(i for i, l in enumerate(lines) if l.startswith("9. The full-cost margin"))
head = next(i for i in range(start, len(lines)) if lines[i].strip() == "price held, pools held")
r9 = {}
for line in lines[head + 2:]:
    m = ROW_9.match(line)
    if not m:
        break
    r9[(int(m.group(1)), int(m.group(2)))] = dict(cost=num(m.group(3)), r3=m.group(6) + "%")

rows, parts = [], []
for label, rate, years in CASES:
    a, b = r61[(rate, years)], r9[(rate, years)]
    check(f"{label}: M13 section 9's cost equals section 6.1's", a["cost"] == b["cost"])
    check(f"{label}: M13's x26 equals $/kg SSO over $7,000", round(a["sso"] / RIDESHARE_2026, 2) == a["x26"])
    rows.append((label, a, b))
    c = r4[(rate, years)]
    check(f"{label}: M13 section 4's cost equals section 6.1's", c["cost"] == a["cost"])
    check(f"{label}: hardware and fixed costs make the cost, to the cent",
          abs(num(c["hardware"]) + num(c["share"]) - c["cost"]) <= CENT_M)
    parts.append((label, c, R3_BY_RATE[rate]))
check("today: $4.90M cost and $8.70M price (doc 01's measures)", rows[0][1]["cost"] == 4.90 and rows[0][1]["price"] == 8.70)
check("the whole-pool line: its x equals $/kg SSO over $7,000", round(num(w.group(5)) / RIDESHARE_2026, 2) == num(w.group(6)))
check("the whole-pool line: its LEO x equals $/kg LEO over $7,000",
      (round(num(w.group(7)) / RIDESHARE_2026, 2), round(num(w.group(8)) / RIDESHARE_2026, 2)) == (num(w.group(9)), num(w.group(10))))
for label, rate, years in CASES[1:]:
    check(f"{label}: revenue with the price held is the rate times today's price",
          abs(num(r66[rate]["held"]) - rate * rows[0][1]["price"] / 1000) <= REVENUE_B)
    check(f"{label}: revenue with the savings passed on is the rate times its price",
          abs(num(r66[rate]["passed"]) - rate * r61[(rate, years)]["price"] / 1000) <= REVENUE_B)

out = ["# Tables from M13, on the investor's settings (pair $39M, 15%; floor $1.5M; pool $100M; 10 years)", ""]
def table(title, header, body):
    out.extend([title, "", header, "|" + "---|" * (header.count("|") - 1)] + body + [""])
table("1. Cost and price a launch (price at today's 43.7% margin)", "| Launches a year | Cost | Price |",
      [f"| {l} | ${a['cost']:.2f}M | ${a['price']:.2f}M |" for l, a, b in rows])
table("2. Cost per kilogram (cost over the payload)", f"| Launches a year | To {LEO_LABEL} | To SSO (200 kg) |",
      [f"| {l} | ${a['cost']*1e6/LEO_KG_HIGH:,.0f} to ${a['cost']*1e6/LEO_KG_LOW:,.0f} | ${a['cost']*1e6/SSO_KG:,.0f} |" for l, a, b in rows])
table("3. Price per kilogram, both orbits (M13 section 6.1)", f"| Launches a year | To {LEO_LABEL} | To SSO (200 kg) |",
      [f"| {l} | ${a['leo_lo']:,.0f} to ${a['leo_hi']:,.0f} | ${a['sso']:,.0f} |" for l, a, b in rows])
table("4. Times SpaceX's rideshare ($/kg over $7,000)", f"| Launches a year | To {LEO_LABEL}, against Bandwagon | To SSO, against Transporter |",
      [f"| {l} | {a['leo_lo']/RIDESHARE_2026:.2f} to {a['leo_hi']/RIDESHARE_2026:.2f} | {a['sso']/RIDESHARE_2026:.2f} |" for l, a, b in rows])
table("5. The margin with the price held at $8.7M",
      "| Launches a year | With R&D and overhead (rule R3, in 2026 dollars; M13 § 9) | On Rocket Lab's launch cost (M13 § 6.1) |",
      [f"| {l} | {b['r3']} | {a['m_measures']} |" for l, a, b in rows])
r400 = rows[3][1]
STUDY = (f"${rows[1][1]['cost']:.2f}M", f"${r400['cost']:.2f}M", f"${r400['sso']:,.0f} ({rows[0][1]['m_measures']})",
         f"${r400['leo_lo']:,.0f} to ${r400['leo_hi']:,.0f} (on {LEO_KG_LOW:.0f} to {LEO_KG_HIGH:.0f} kg, at Bandwagon's 45 degrees)")
table("6. Beside the investor's earlier analysis (400 a year for his 200-to-400 tier)", "| | His earlier analysis | This study |",
      [f"| {label} | {his} | {ours} |" for (label, his), ours in zip(HIS, STUDY, strict=True)])
out.append(f"At 100 a year on the whole ${w.group(1)}M pool (the rule gives ${w.group(2)}M; M13 § 3), after 10 years: cost ${w.group(3)}M,"
           f" price ${w.group(4)}M; ${w.group(5)}/kg to SSO ({w.group(6)} times rideshare) and ${w.group(7)} to ${w.group(8)}/kg to the"
           f" 45-degree LEO ({w.group(9)} to {w.group(10)} times); with the price held, {w.group(11)} on launch cost and {w.group(12)}"
           f" with R&D and overhead (rule R3, in 2026 dollars).")
out.append("")
table("7. Cost a launch and price per kilogram at today's margin, both orbits (the root README's summary)",
      "| Launches a year | Cost a launch | Price per kg to LEO, today's margin | Price per kg to SSO, today's margin |",
      [f"| {l} | ${a['cost']:.2f}M | ${a['leo_lo']:,.0f} to ${a['leo_hi']:,.0f} | ${a['sso']:,.0f} |" for l, a, b in rows])
table("8. A launch's cost, part by part (M13 section 4's hardware and fixed costs; section 9's R&D and overhead, rule R3)",
      "| Launches a year | Hardware a launch | Fixed costs a launch | R&D and overhead a launch |",
      [f"| {l} | ${c['hardware']}M{' (the floor)' if c['floor'] else ''} | ${c['share']}M | ${r3}M |" for l, c, r3 in parts])
table("9. Revenue a year with demand assumed, $B (M13 section 6.6)",
      "| Launches a year | Revenue a year, price held at $8.7M | Revenue a year, savings passed on |",
      [f"| {l} | ${r66[rate]['held']}B | ${r66[rate]['passed']}B |" for l, rate, years in CASES[1:]])
pen_lo, pen_hi = 1 - SSO_KG / LEO_KG_LOW, 1 - SSO_KG / LEO_KG_HIGH
out.append(f"SSO's penalty: 200 kg against {LEO_KG_LOW:.0f} to {LEO_KG_HIGH:.0f} kg is {pen_lo:.0%} to {pen_hi:.0%} less payload;"
           f" SSO's $/kg is {LEO_KG_LOW/SSO_KG:.2f} to {LEO_KG_HIGH/SSO_KG:.2f} times LEO's.")
out.append("")
failed = [n for n, ok in checks if not ok]
out.append("Checks")
out.extend(f"  {'ok  ' if ok else 'FAIL'} {n}" for n, ok in checks)
out.append(f"{len(checks)} checks, {len(failed)} failed")
if failed:
    sys.stderr.write("".join(f"  FAIL {n}\n" for n in failed))
    raise SystemExit(f"{len(checks)} checks, {len(failed)} failed; {OUT.name} left as it was")
OUT.write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"{len(checks)} checks, {len(failed)} failed")
