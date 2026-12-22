"""Generate the README visuals for the Procurement platform as SVG files.

Pure Python (standard library only), so it runs anywhere:

    python scripts/generate_visuals.py

Charts are drawn from a SEEDED SYNTHETIC dataset that mirrors the shape of the
real Gold-layer tables (fact_procurement, dim_item). No organisational data
is used, and every chart says so on the image itself.
"""
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)
random.seed(42)

# Palette: validated categorical slots 1-3, text inks, surfaces.
BLUE, ORANGE, AQUA, RED = "#257de0", "#f47230", "#00b894", "#ec4647"
TEXT, TEXT2, GRID, SURFACE, CARD = "#191919", "#666666", "#e6e6e6", "#ffffff", "#f6f8fb"
FONT = "font-family:'Segoe UI',Helvetica,Arial,sans-serif"
SYNTH = "Illustrative only: synthetic sample data, not organisational data"


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" style="{FONT}">'
            f'<rect width="{w}" height="{h}" rx="12" fill="{SURFACE}"/>{body}</svg>')


def text(x, y, s, size=13, color=TEXT, weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{s}</text>')


def bar(x, y, w, h, color):
    """Vertical bar, 4px rounded top, square at the baseline."""
    r = min(4, w / 2, h)
    return (f'<path d="M{x},{y + h} V{y + r} Q{x},{y} {x + r},{y} H{x + w - r} '
            f'Q{x + w},{y} {x + w},{y + r} V{y + h} Z" fill="{color}"/>')


def hbar(x, y, w, h, color):
    """Horizontal bar, 4px rounded end, square at the baseline."""
    r = min(4, h / 2, w)
    return (f'<path d="M{x},{y} H{x + w - r} Q{x + w},{y} {x + w},{y + r} '
            f'V{y + h - r} Q{x + w},{y + h} {x + w - r},{y + h} H{x} Z" fill="{color}"/>')


# --------------------------------------------------------------------------
# Synthetic data shaped like the Gold layer
# --------------------------------------------------------------------------
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
monthly = [round(118 + 22 * math.sin(i / 1.9) + random.uniform(-8, 8), 1) for i in range(12)]
categories = {"Pharmaceuticals": 412, "Medical supplies": 318, "Lab reagents": 196,
              "Surgical items": 151, "Equipment & spares": 97, "Other": 64}
movement = {"Fast moving": 61, "Slow moving": 24, "Dead stock": 15}  # % of items
po_count, suppliers, discount = 18_420, 640, 3.8


def dashboard():
    W, H = 960, 600
    b = [text(28, 44, "Procurement Overview: Power BI dashboard preview", 20, weight=600),
         text(28, 68, "KPI cards, monthly spend, spend by category and item movement status (12 months)", 13, TEXT2)]
    # KPI tiles
    kpis = [("Total purchase value", f"PKR {sum(monthly):,.0f}M"), ("Purchase orders", f"{po_count:,}"),
            ("Active suppliers", f"{suppliers:,}"), ("Avg. discount", f"{discount}%")]
    tw = (W - 56 - 3 * 16) / 4
    for i, (label, value) in enumerate(kpis):
        x = 28 + i * (tw + 16)
        b += [f'<rect x="{x}" y="88" width="{tw}" height="78" rx="10" fill="{CARD}"/>',
              text(x + 16, 114, label, 12, TEXT2), text(x + 16, 148, value, 24, weight=650)]
    # Monthly spend column chart
    cx, cy, cw, ch = 28, 196, 560, 330
    b += [f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch + 50}" rx="10" fill="{CARD}"/>',
          text(cx + 16, cy + 26, "Monthly purchase value (PKR M)", 14, weight=600)]
    px, py, pw, ph = cx + 48, cy + 50, cw - 70, ch - 40
    top = 160
    for t in range(0, top + 1, 40):
        y = py + ph - ph * t / top
        b += [f'<line x1="{px}" x2="{px + pw}" y1="{y}" y2="{y}" stroke="{GRID}"/>',
              text(px - 8, y + 4, t, 11, TEXT2, anchor="end")]
    step = pw / 12
    for i, v in enumerate(monthly):
        h = ph * v / top
        b.append(bar(px + i * step + 6, py + ph - h, step - 12, h, BLUE))
        b.append(text(px + i * step + step / 2, py + ph + 18, MONTHS[i], 11, TEXT2, anchor="middle"))
    peak = max(range(12), key=lambda i: monthly[i])
    b.append(text(px + peak * step + step / 2, py + ph - ph * monthly[peak] / top - 8,
                  f"{monthly[peak]:.0f}", 11, TEXT, 600, "middle"))
    # Category horizontal bars
    rx, ry, rw = 604, 196, 328
    b += [f'<rect x="{rx}" y="{ry}" width="{rw}" height="200" rx="10" fill="{CARD}"/>',
          text(rx + 16, ry + 26, "Spend by category (PKR M)", 14, weight=600)]
    mx = max(categories.values())
    for i, (k, v) in enumerate(categories.items()):
        y = ry + 44 + i * 25
        b += [text(rx + 16, y + 13, k, 11, TEXT2),
              hbar(rx + 138, y + 2, (rw - 200) * v / mx, 14, BLUE),
              text(rx + 144 + (rw - 200) * v / mx, y + 13, v, 11, TEXT)]
    # Movement status stacked bar
    sy = 412
    b += [f'<rect x="{rx}" y="{sy}" width="{rw}" height="164" rx="10" fill="{CARD}"/>',
          text(rx + 16, sy + 26, "Item movement status (% of items)", 14, weight=600)]
    x0, bw = rx + 16, rw - 32
    colors = [BLUE, ORANGE, AQUA]
    for (k, v), c in zip(movement.items(), colors):
        w = bw * v / 100
        b.append(f'<rect x="{x0}" y="{sy + 44}" width="{max(w - 2, 0)}" height="26" fill="{c}"/>')
        x0 += w
    for i, ((k, v), c) in enumerate(zip(movement.items(), colors)):
        lx = rx + 16 + i * 104
        b += [f'<rect x="{lx}" y="{sy + 88}" width="10" height="10" rx="2" fill="{c}"/>',
              text(lx + 16, sy + 98, k, 11, TEXT2), text(lx + 16, sy + 118, f"{v}%", 15, TEXT, 600)]
    b.append(text(rx + 16, sy + 148, "Rule: no movement in 185 days = slow; 365 = dead", 10.5, TEXT2))
    b.append(text(28, H - 14, SYNTH, 11, TEXT2))
    return svg(W, H, "".join(b))


def monitoring():
    W, H = 960, 360
    runs = [random.randint(38_000, 52_000) for _ in range(30)]
    failed = 17
    b = [text(28, 40, "Pipeline monitoring: rows loaded per daily incremental run (last 30 days)", 18, weight=600),
         text(28, 62, "From the process-log table written by every notebook run. One failed run was logged, alerted by email and re-run the same day.", 12.5, TEXT2)]
    px, py, pw, ph = 76, 86, 856, 200
    top = 60_000
    for t in range(0, top + 1, 20_000):
        y = py + ph - ph * t / top
        b += [f'<line x1="{px}" x2="{px + pw}" y1="{y}" y2="{y}" stroke="{GRID}"/>',
              text(px - 8, y + 4, f"{t // 1000}k", 11, TEXT2, anchor="end")]
    step = pw / 30
    for i, v in enumerate(runs):
        h = ph * v / top
        c = RED if i == failed else BLUE
        b.append(bar(px + i * step + 3, py + ph - h, step - 6, h, c))
        if i % 5 == 0:
            b.append(text(px + i * step + step / 2, py + ph + 18, f"Day {i + 1}", 11, TEXT2, anchor="middle"))
    fx = px + failed * step + step / 2
    b += [f'<line x1="{fx}" x2="{fx}" y1="{py + ph - ph * runs[failed] / top - 6}" y2="{py + 2}" stroke="{TEXT2}" stroke-dasharray="3 3"/>',
          text(fx + 6, py + 12, "⚠ Failed run: logged, email alert sent, re-run", 11.5, TEXT, 600)]
    b += [f'<rect x="{px}" y="{H - 42}" width="10" height="10" rx="2" fill="{BLUE}"/>', text(px + 16, H - 33, "Succeeded", 11, TEXT2),
          f'<rect x="{px + 96}" y="{H - 42}" width="10" height="10" rx="2" fill="{RED}"/>', text(px + 112, H - 33, "Failed, then re-run", 11, TEXT2)]
    b.append(text(28, H - 12, SYNTH, 11, TEXT2))
    return svg(W, H, "".join(b))


def impact():
    """Before/after cards. Figures are from the production project (CV), not synthetic."""
    W, H = 960, 330
    cards = [("Refresh cadence", "Monthly, manual", "Daily incremental loads"),
             ("Source ingestion", "20+ Excel files merged by hand", "Automated pipelines, archiving and audit logs"),
             ("Semantic model", "Hundreds of ad hoc measures, duplicate tables", "One star-schema Gold Warehouse"),
             ("Data access", "Everyone sees everything", "Row/column/schema security by region, plus self-service T-SQL and a Data Agent")]
    b = [text(28, 42, "Business impact: before and after the Fabric platform", 20, weight=600)]
    cw = (W - 56 - 3 * 16) / 4
    for i, (title, before, after) in enumerate(cards):
        x = 28 + i * (cw + 16)
        b += [f'<rect x="{x}" y="64" width="{cw}" height="236" rx="12" fill="{CARD}"/>',
              f'<rect x="{x}" y="64" width="{cw}" height="6" rx="3" fill="{BLUE}"/>',
              text(x + 16, 98, title, 15, weight=650),
              text(x + 16, 124, "BEFORE", 10.5, TEXT2, 600)]
        b += wrap(x + 16, 144, before, cw - 32, 13, TEXT2)
        b += [text(x + 16, 206, "AFTER", 10.5, BLUE, 700)]
        b += wrap(x + 16, 226, after, cw - 32, 13.5, TEXT, 600)
    return svg(W, H, "".join(b))


def wrap(x, y, s, width, size, color, weight=400):
    per_line = int(width / (size * 0.55))
    lines, cur = [], ""
    for word in s.split():
        if len(cur) + len(word) + 1 > per_line:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}".strip()
    lines.append(cur)
    return [text(x, y + i * (size + 5), ln, size, color, weight) for i, ln in enumerate(lines)]


if __name__ == "__main__":
    for name, fn in [("dashboard-preview.svg", dashboard), ("pipeline-monitoring.svg", monitoring),
                     ("business-impact.svg", impact)]:
        (OUT / name).write_text(fn(), encoding="utf-8")
        print("wrote", OUT / name)
