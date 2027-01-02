"""Draw the two report sketches in docs/proposals/first-reports.md.

Every number is made up. Run it from anywhere:

    python .scripts/docs/report_sketches.py
"""
import pathlib
from xml.sax.saxutils import escape

OUT = pathlib.Path(__file__).resolve().parents[2] / "docs" / "proposals" / "images"
WIDTH = 960
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
BLUE, ORANGE = "#257de0", "#f47230"


class Sketch:
    def __init__(self, height, title, subtitle, description):
        self.height = height
        self.items = []
        self.description = description
        self.title = title
        self.text(32, 44, title, 22, INK, weight=600)
        self.text(32, 68, subtitle, 13, MUTED)

    def text(self, x, y, value, size=12, color=MUTED, anchor="start", weight=400):
        self.items.append(
            f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{color}" '
            f'text-anchor="{anchor}" font-weight="{weight}">{escape(str(value))}</text>')

    def line(self, x1, y1, x2, y2, color=GRID, width=1, dash=None):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(
            f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" '
            f'stroke="{color}" stroke-width="{width}"{extra}/>')

    def bar(self, x, y, w, h, color):
        """A bar that grows to the right, rounded only at its data end."""
        r = min(4, w / 2)
        self.items.append(
            f'<path d="M{x:g} {y:g}h{w - r:g}a{r:g} {r:g} 0 0 1 {r:g} {r:g}v{h - 2 * r:g}'
            f'a{r:g} {r:g} 0 0 1 -{r:g} {r:g}h-{w - r:g}z" fill="{color}"/>')

    def column(self, x, base, w, h, color):
        """A column that grows upward, rounded only at its data end."""
        r = min(4, h / 2)
        self.items.append(
            f'<path d="M{x:g} {base:g}v-{h - r:g}a{r:g} {r:g} 0 0 1 {r:g} -{r:g}h{w - 2 * r:g}'
            f'a{r:g} {r:g} 0 0 1 {r:g} {r:g}v{h - r:g}z" fill="{color}"/>')

    def tiles(self, tiles):
        step = (WIDTH - 64) / len(tiles)
        for i, (label, value, note) in enumerate(tiles):
            x = 32 + i * step
            self.text(x, 112, label, 13, MUTED)
            self.text(x, 146, value, 30, INK, weight=600)
            self.text(x, 168, note, 12, MUTED)
        self.line(32, 190, WIDTH - 32, 190)

    def heading(self, x, title, note):
        self.text(x, 222, title, 15, INK, weight=600)
        self.text(x, 241, note, 12, MUTED)

    def bars(self, x, rows, top, longest, unit="", room=150, width=230):
        for i, (label, value) in enumerate(rows):
            y = 262 + i * 34
            self.text(x + room - 10, y + 14, label, 12, INK, anchor="end")
            length = value / longest * width
            self.bar(x + room, y, length, 20, BLUE)
            self.text(x + room + length + 8, y + 14, f"{value:.1f}%" if unit else value, 12, INK)
        self.line(x + room, 256, x + room, 262 + len(rows) * 34 - 8, "#b3b3b3")

    def save(self, name, footer):
        y = self.height - 46
        self.line(32, y, WIDTH - 32, y)
        self.text(32, y + 26, footer, 12, MUTED)
        self.text(WIDTH - 32, y + 26, "Sketch with made-up numbers", 12, INK, anchor="end", weight=600)
        body = "\n".join(self.items)
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {self.height}" '
            f'width="{WIDTH}" height="{self.height}" role="img" aria-labelledby="t d" '
            f'font-family="Segoe UI, system-ui, -apple-system, Helvetica, Arial, sans-serif">\n'
            f'<title id="t">{escape(self.title)}</title>\n<desc id="d">{escape(self.description)}</desc>\n'
            f'<rect width="{WIDTH}" height="{self.height}" fill="#ffffff"/>\n{body}\n</svg>\n',
            encoding="utf-8", newline="\n")


def axis(s, left, right, base, top, highest, ticks):
    """Gridlines and their labels. Returns a function from a value to its height."""
    scale = (base - top) / highest
    for tick in ticks:
        y = base - tick * scale
        s.line(left, y, right, y, "#b3b3b3" if tick == 0 else GRID)
        s.text(left - 8, y + 4, tick, 12, MUTED, anchor="end")
    return lambda value: value * scale


def positions():
    offices = [("Inspections", 96, 16), ("Field Services", 120, 13), ("Finance", 58, 5),
               ("Legal", 34, 2), ("Human Resources", 40, 2), ("Technology", 64, 3)]
    total = sum(o[1] for o in offices)
    vacant = sum(o[2] for o in offices)
    frozen, old = 13, 17
    filled = total - vacant - frozen
    plan = [("Oct to Dec", 35, 28), ("Jan to Mar", 30, 31), ("Apr to Jun", 32, None), ("Jul to Sep", 23, None)]
    s = Sketch(540, "Positions", "All offices. Counted on March 31.",
               f"{total} positions, {vacant} vacant, by office, and hires against the plan by quarter.")
    s.tiles([("Positions", total, "Established and not abolished"),
             ("Filled", filled, f"{frozen} more are frozen"),
             ("Vacant", vacant, f"{vacant / total:.1%} of all positions"),
             ("Vacant over six months", old, f"{old / total:.1%} of all positions")])
    s.heading(32, "Vacancy rate by office", "Vacant, as a share of all positions")
    rows = [(name, round(v / n * 100, 1)) for name, n, v in offices]
    s.bars(32, rows, 262, 16.7, "%")
    left, right, base, top = 560, 928, 462, 292
    s.heading(524, "Hires against the plan", "People hired in each quarter")
    for x, color, label in ((524, ORANGE, "Planned"), (606, BLUE, "Hired")):
        s.items.append(f'<rect x="{x}" y="256" width="10" height="10" rx="2" fill="{color}"/>')
        s.text(x + 16, 265, label, 12, INK)
    height = axis(s, left, right, base, top, 40, (0, 10, 20, 30, 40))
    band = (right - left) / 4
    for i, (label, planned, hired) in enumerate(plan):
        middle = left + band * (i + .5)
        s.column(middle - 23, base, 22, height(planned), ORANGE)
        s.text(middle - 12, base - height(planned) - 6, planned, 12, INK, anchor="middle")
        if hired is not None:
            s.column(middle + 1, base, 22, height(hired), BLUE)
            s.text(middle + 12, base - height(hired) - 6, hired, 12, INK, anchor="middle")
        s.text(middle, base + 18, label, 12, MUTED, anchor="middle")
    s.save("report-positions.svg", "Left out: 6 positions with no established date.")


def hiring():
    steps = [("Get ready", 9), ("Open to applicants", 14), ("Rate and refer", 12),
             ("Interview and choose", 18), ("Make the offer", 5), ("Vetting and first day", 16)]
    average = sum(d for _, d in steps)
    hires, left_out, met, target = 59, 6, 34, 80
    counted = hires - left_out
    quarters = [("Oct", 96), ("Jan", 91), ("Apr", 88), ("Jul", 83), ("Oct", 76), ("Jan", 72)]
    s = Sketch(540, "Hiring", "All offices. People who started between October 1 and March 31. Calendar days.",
               f"{hires} hires, averaging {average} days against a target of {target}, by step and over six quarters.")
    s.tiles([("Hires", hires, f"{counted} counted below"),
             ("Average time to hire", f"{average} days", f"The target is {target}"),
             ("Met the target", f"{met / counted:.0%}", f"{met} of {counted}"),
             ("Left out", left_out, "A date is missing")])
    s.heading(32, "Where the time goes", "Average days in each step")
    s.bars(32, steps, 262, 18, "")
    left, right, base, top = 560, 860, 462, 268
    s.heading(524, "Average days to hire", "By the quarter people started, named by its first month")
    height = axis(s, left, right, base, top, 120, (0, 30, 60, 90, 120))
    band = (right - left) / (len(quarters) - 1)
    y = base - height(target)
    s.line(left, y, right, y, MUTED, 1.5, "6 4")
    s.text(right + 10, y - 4, f"Target {target}", 12, MUTED)
    points = [(left + band * i, base - height(v)) for i, (_, v) in enumerate(quarters)]
    path = " ".join(f"{px:g},{py:g}" for px, py in points)
    s.items.append(f'<polyline points="{path}" fill="none" stroke="{BLUE}" stroke-width="2" '
                   f'stroke-linejoin="round" stroke-linecap="round"/>')
    for (px, py), (label, value) in zip(points, quarters):
        s.items.append(f'<circle cx="{px:g}" cy="{py:g}" r="5" fill="{BLUE}" stroke="#ffffff" stroke-width="2"/>')
        s.text(px, base + 18, label, 12, MUTED, anchor="middle")
    s.text(points[0][0] + 10, points[0][1] - 8, quarters[0][1], 12, INK)
    s.text(points[-1][0] + 10, points[-1][1] + 12, quarters[-1][1], 12, INK)
    s.save("report-hiring.svg", "Left out: 6 hires. 4 have no approval date, and 2 have no first day.")


if __name__ == "__main__":
    positions()
    hiring()
    print("Drew two sketches in", OUT)
