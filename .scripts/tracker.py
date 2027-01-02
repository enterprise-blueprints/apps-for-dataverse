"""Write docs/tracker.md from docs/tracker.csv.

Usage (from the repository root):
    python -X utf8 .scripts/tracker.py           write the page
    python -X utf8 .scripts/tracker.py --check   change nothing, and fail if the page or the CSV is out of date

Edit the CSV, never the page. The page's counts come from the CSV, and its list of solutions comes from their source
and releases. If the library is checked out beside this repository, the script also compares the CSV's library_file
column with the library's data. Set BLUEPRINTS_DATA to use another copy.

Values: matched and tested take yes or no, and stay empty until the domain is written. design takes yes once the design and
its columns are approved, or sketch. structure, functionality and released take yes, some or no, and structure also takes old, for
a module from before the designs. app is empty for a domain that only the library covers, and "Yes" when its module has no name yet.
"""
import csv
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from release import ROOT, all_solutions  # noqa: E402

CSV = ROOT / "docs" / "tracker.csv"
PAGE = ROOT / "docs" / "tracker.md"
LIBRARY = Path(os.environ.get("BLUEPRINTS_DATA", ROOT.parent / "enterprise-blueprints.github.io" / "data"))
SHOW = {"yes": "Done", "some": "Started", "old": "Older module", "sketch": "Sketch", "no": "–", "": ""}
OPEN_ITEMS = "The records and links the apps had are added. Questions and tests are left."  # phase 1's other half, listed in the library's backlog. Change it when they're settled.
ALLOWED = {
    "tested": {"yes", "no", ""}, "matched": {"yes", "no", ""}, "design": {"yes", "sketch"},
    "structure": {"yes", "some", "old", "no", ""}, "functionality": {"yes", "some", "no", ""}, "released": {"yes", "some", "no", ""},
}


def problems(rows):
    found = []
    for r in rows:
        for column, allowed in ALLOWED.items():
            if r[column] not in allowed:
                found.append(f"{r['name']}: {column} is '{r[column]}'")
        if r["kind"] == "Domain" and bool(r["library_file"]) != bool(r["tested"] and r["matched"]):
            found.append(f"{r['name']}: fill in library_file, tested and matched together")
    if LIBRARY.exists():
        written = {p.stem for p in LIBRARY.glob("*.json") if not p.name.endswith(".schema.json") and p.stem != "shared"}
        listed = {r["library_file"] for r in rows if r["library_file"]}
        found += [f"The library has {f}, and no row names it" for f in sorted(written - listed)]
        found += [f"A row names {f}, and the library doesn't have it" for f in sorted(listed - written)]
    return found


def table(head, body):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + " --- |" * len(head), *("| " + " | ".join(r) + " |" for r in body)])


def count(rows, column, value="yes"):
    return sum(r[column] == value for r in rows)


def page(rows):
    domains = [r for r in rows if r["kind"] == "Domain"]
    chosen = [r for r in domains if r["design"] == "yes"]
    waiting = [r for r in domains if r["design"] == "sketch"]
    written = [r for r in domains if r["library_file"]]
    to_write = [r for r in chosen if not r["library_file"]]
    apps = [r for r in rows if r["design"] == "yes" and r["app"]]
    pilot = [r for r in rows if r["name"] in ("Fees and Debts", "Public records requests")]
    pilot_done = sum(r["structure"] == r["functionality"] == "yes" for r in pilot)

    def progress(column):
        started = count(apps, column, "some")
        return f"{count(apps, column)} of {len(apps)}" + (f", and {started} started" if started else "")

    phases = [
        ["1", "Library", "Match the published domains to the [column review](proposals/column-review.md) and settle open items", f"{count(written, 'matched')} of {len(written)} matched. {OPEN_ITEMS}"],
        ["2", "Library", "Write the designed domains, test them, and update their app columns", f"{len(chosen) - len(to_write)} of {len(chosen)} written, {len(to_write)} to go"],
        ["3", "Apps", "Build Fees and Debts and Public Records all the way through, to test the shared patterns", f"{pilot_done} of {len(pilot)}"],
        ["4", "Apps", "Structure: tables, columns, forms, views, numbers, names, ownership and basic roles", progress("structure")],
        ["5", "Apps", "Functionality: flows, server rules, deadlines and detailed access", progress("functionality")],
        ["6", "Apps", "Finish: sample data, screen checks and releases", progress("released")],
    ]
    out = [
        "# Tracker", "",
        "[Goal, approach and progress](overview.md) · [Handoff](handoff.md) · [Build order](proposals/patterns-and-build-order.md#a-build-order) · [Full list of domains](domain-list.md)", "",
        "Every domain and app, and how far each one has got. `.scripts/tracker.py` writes this page from [tracker.csv](tracker.csv), so edit that file and run the script.", "",
        "## The plan", "",
        "**Approved by the maintainer January 2, 2027.** The library comes first, then the apps in layers. The [build order](proposals/patterns-and-build-order.md#the-six-phases) says why, and [the handoff](handoff.md#what-to-do-next) says what to do next.", "",
        table(["Phase", "Where", "What", "Done"], phases), "",
        f"{len(waiting)} more domains are sketched and wait until later.", "",
        "## How to read it", "",
        "- **Written, Tested and Matched** are about the library. Tested means compared with real requests for software. Matched means its records follow the column review.",
        "- **Design** is done once the maintainer has approved the design and its columns.",
        "- **Structure, Function and Released** are about the app, as the phases above describe them. They measure it against the approved design, so an older release doesn't count.",
        "- **Started** means part of it is there. **Older module** means there's one from before the designs, to rework or split. A dash means not started.",
        "- **Step** is its place in the build order.", "",
        "## Domains", "",
    ]
    head = ["Domain", "Written", "Tested", "Matched", "App", "Design", "Structure", "Function", "Released", "Step"]
    stages = ("design", "structure", "functionality", "released")
    for area in dict.fromkeys(r["area"] for r in domains):
        body = []
        for r in (r for r in domains if r["area"] == area):
            app = {"": "Library only", "Yes": "Planned"}.get(r["app"], r["app"])
            body.append([r["name"], "Done" if r["library_file"] else "–", SHOW[r["tested"]], SHOW[r["matched"]], app, *(SHOW[r[c]] for c in stages), r["step"]])
        out += [f"### {area}", "", table(head, body), ""]
    for kind, title, intro in (
        ("Shared", "Shared layers", "These hold what several modules use, so the library has no domain for them."),
        ("Everyday", "Everyday apps", "General apps for any department, which [stay out of the library](handoff-extra-apps.md). Gamification stays as it is for now."),
    ):
        body = [[r["name"], r["area"], *(SHOW[r[c]] for c in stages), r["step"]] for r in rows if r["kind"] == kind]
        if kind == "Everyday":
            out += [f"## {title}", "", intro, "", table(["App", "Design", "Structure", "Function", "Released"], [[b[0], *b[2:6]] for b in body]), ""]
        else:
            out += [f"## {title}", "", intro, "", table(["Solution", "Layer", "Design", "Structure", "Function", "Released", "Step"], body), ""]
    body = []
    for s in all_solutions():
        src = s.folder / "src"
        tables = sum(p.is_dir() and p.name.lower().startswith("appbase_") for p in (src / "Entities").glob("*"))
        flows = len(list((src / "Workflows").glob("*.json")))
        body.append([s.short_name, s.layer[1], str(tables), str(flows) if flows else "–", "Yes" if any((src / "Roles").glob("*")) else "–", s.last_release() or "Never"])
    body.sort(key=lambda b: (["Core", "Features", "Foundation", "Domain"].index(b[1]), b[0]))
    out += ["## What's in the repository today", "", "Read from each solution's source and releases. Tables are the solution's own.", "",
            table(["Solution", "Layer", "Tables", "Flows", "Security roles", "Last release"], body), ""]
    return "\n".join(out)


def main():
    with CSV.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    found = problems(rows)
    text = page(rows)
    if "--check" in sys.argv:
        if not PAGE.exists() or PAGE.read_text(encoding="utf-8") != text:
            found.append("docs/tracker.md is out of date. Run .scripts/tracker.py.")
    elif not found:
        PAGE.write_text(text, encoding="utf-8", newline="\n")
        print(f"Wrote {PAGE.relative_to(ROOT).as_posix()}")
    if found:
        raise SystemExit("\n".join(found))


if __name__ == "__main__":
    main()
