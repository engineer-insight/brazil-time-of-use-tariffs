"""Illustrative tariff comparison. Python 3.9+ with no external dependencies.

Run 'python example.py' for the calculations. Add '--figures' to regenerate
the two SVG plots. All input volumes are integer kWh and prices are BRL cents
per kWh. The expensive window runs from 18:00 to 24:00 every day. The example
excludes generation, taxes and other charges. These are fictional prices.
"""
from fractions import Fraction
from pathlib import Path
from argparse import ArgumentParser

FLAT, LOW, HIGH = 90, 60, 150
BANDS = ("00-06", "06-12", "12-18", "18-24")
PROFILES = {"A": (30, 75, 135, 60), "B": (30, 45, 60, 165)}

def costs(total, expensive):
    """Flat and time-of-use amounts in cents for a fixed monthly volume."""
    if not 0 <= expensive <= total:
        raise ValueError("The expensive window must be within the monthly total")
    return total * FLAT, (total - expensive) * LOW + expensive * HIGH

def threshold(total):
    """Energy in the expensive window that gives the same bill under both rates."""
    return Fraction(total * (FLAT - LOW), HIGH - LOW)

def bounds(total, known, expensive_known):
    """Bounds in cents when the monthly total is known and timestamps are missing."""
    if not 0 <= expensive_known <= known <= total:
        raise ValueError("Inconsistent readings")
    lo = expensive_known
    hi = expensive_known + (total - known)
    return tuple(costs(total, k)[1] - costs(total, k)[0] for k in (lo, hi))

def chart(pt):
    """Cost relative to the flat rate. Positions use the same linear scale."""
    def label(x, y, content, color="#241833", size=23, anchor="start", weight=450):
        return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
                f'text-anchor="{anchor}" font-weight="{weight}">{content}</text>')
    def money(cents):
        x = f"{abs(cents)/100:.2f}"
        return (("−" if cents < 0 else "+" if cents else "") +
                ("R$ " + x.replace(".", ",") if pt else "BRL " + x))
    title = "Diferença mensal frente à tarifa uniforme" if pt else "Monthly difference from the flat rate"
    alt = ("Consumo de 300 kWh. Equilíbrio com 100 kWh no período caro." if pt else
           "Monthly use of 300 kWh. Break-even at 100 kWh in the high-price window.")
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="470" '
           'viewBox="0 0 1080 470" role="img" aria-labelledby="title desc" '
           'font-family="DejaVu Sans,Arial,sans-serif">',
           f'<title id="title">{title}</title><desc id="desc">{alt}</desc>',
           '<rect width="1080" height="470" fill="#faf9fc"/>',
           label(36,55,title,"#35204f",34,weight=700),
           label(36,99,"300 kWh/mês  ·  Valores ilustrativos" if pt else
                 "300 kWh/month  ·  Illustrative prices","#62596e",23),
           label(36,157,"Uso das 18h às 24h" if pt else "Use from 6 pm to midnight","#62596e",21),
           label(585,157,"R$ 0" if pt else "BRL 0","#51435f",21,anchor="middle"),
           '<path d="M585 170V444" stroke="#745e8e" stroke-width="2"/>']
    for j,(name,vol) in enumerate([("A",60),("B",165),("B − 40",125),("B − 65",100)]):
        y = 203 + j * 69
        flat, variable = costs(300,vol)
        delta = variable - flat
        fill = "#086760" if delta < 0 else "#602a90" if delta > 0 else "#43374d"
        x = 585 + delta * .041
        out += [label(36,y+8,name,weight=700),label(145,y+8,f"{vol} kWh"),
                f'<rect x="{min(x,585)}" y="{y-15}" width="{abs(x-585)}" height="30" fill="{fill}"/>',
                label(x+14 if delta>=0 else x-14,y+8,money(delta),fill,23,
                      "start" if delta>=0 else "end",700)]
        if not delta:
            out.append(f'<circle cx="585" cy="{y}" r="6" fill="{fill}"/>')
    return "\n".join(out + ["</svg>"]) + "\n"

def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--figures", action="store_true")
    args = parser.parse_args()
    for name, readings in PROFILES.items():
        total, high = sum(readings), readings[-1]
        flat, tou = costs(total,high)
        print(name, "total kWh", total, "expensive kWh", high,
              "flat BRL",flat/100,"time-of-use BRL",tou/100,
              "shift to break even (kWh)",max(0,high-threshold(total)))
    for shift in (40,65):
        flat, tou = costs(300,165-shift)
        print("B shifts",shift,"kWh: BRL",tou/100,"delta BRL",(tou-flat)/100)
    print("Unknown time for 5 kWh, difference in BRL:",
          tuple(v/100 for v in bounds(300,295,98)))
    assert costs(300,60) == (27000,23400)
    assert costs(300,165) == (27000,32850)
    assert costs(300,125) == (27000,29250)
    assert threshold(300) == 100 and costs(300,100) == (27000,27000)
    assert bounds(300,295,98) == (-180,270)
    if args.figures:
        for lang in ("pt","en"):
            Path(__file__).with_name(f"price-window-{lang}.svg").write_text(
                chart(lang=="pt"),encoding="utf-8")

if __name__ == "__main__":
    main()
