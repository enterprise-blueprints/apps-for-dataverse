"""Build the docs site into _site/.

Usage (from the repository root):
    python .scripts/site/build.py            build _site/
    python .scripts/site/build.py --serve    build, then serve it at http://localhost:4331/

The site reads each module's unpacked solution source, so it always matches what
the solution installs. site/modules.json picks the modules to show and holds the
text the source can't supply. The page is plain HTML, CSS and JavaScript:
_site/index.html holds the catalog, the docs and the search index, and each
module's data is a script in _site/data/, loaded when a page needs it. Every link
is relative, so the site works from disk and under a GitHub Pages project path.

Needs the markdown package: pip install markdown
"""
import argparse
import datetime
import html
import json
import posixpath
import re
import shutil
import sys
from pathlib import Path

import markdown

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import extract  # noqa: E402
import release  # noqa: E402

ROOT = release.ROOT
SITE = ROOT / "site"
OUT = ROOT / "_site"
REPO = "https://github.com/enterprise-blueprints/apps-for-dataverse"
LIBRARY = "https://enterprise-blueprints.github.io/"

AREAS = {
    "features": "Shared features",
    "foundation": "Foundation",
    "adjudication": "Adjudication",
    "oversight": "Oversight and integrity",
    "public-services": "Public services",
    "workforce": "Workforce",
    "financial": "Financial",
    "administrative": "Administrative",
    "operations": "Operations",
}

# The docs the site shows, in menu order: path under docs/, then a one-line summary.
DOCS = [
    ("overview", "What the project is for, how we work on it and how far it has got."),
    ("tracker", "Every domain and app, and how far each one has got."),
    ("design-conventions", "The rules for tables, columns, choices, people and how modules layer on each other."),
    ("building", "How to change a module: the build workflow and the helper scripts."),
    ("dataverse-notes", "What we've learned about how Dataverse and Power Automate behave."),
    ("releasing", "How versions are numbered and how a module is released."),
    ("backlog", "What's planned next, module by module."),
    ("domain-list", "Every public sector domain the library and the modules have or might add, with priorities."),
    ("patterns", "Which domains are designed, and the shapes that repeat across them."),
    ("handoff", "Where the work stands on January 1, 2027, and how to pick it up."),
    ("handoff-extra-apps", "The general department apps designed beyond the domains, and how to build them later."),
]


# ---------- Markdown ----------

PROBLEMS = []  # what check_site() and render_markdown() found wrong; any of these fails the build

def render_markdown(path: Path, route: str, routes: dict, drop_title=True):
    """Render a Markdown file, pointing its links at site pages where there is one and at GitHub otherwise.

    route is the page the document appears on. In-page anchors become route:anchor, which the
    viewer scrolls to. routes maps repository paths (files or folders) to site routes.
    """
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if drop_title:
        text = re.sub(r"\A# .*\n+", "", text)
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists", "toc"],
                             extension_configs={"toc": {"slugify": github_slug}})
    base = path.parent.relative_to(ROOT).as_posix()

    def fix(match):
        href = html.unescape(match.group(1))
        if re.match(r"^[a-z]+:", href):
            return f'href="{html.escape(href)}" rel="noopener"'
        target, _, anchor = href.partition("#")
        if not target:
            return f'href="#{route}:{anchor}"'
        rel = posixpath.normpath(posixpath.join(base, target)).rstrip("/")
        site_route = routes.get(rel)
        if site_route:
            return f'href="#{site_route}{":" + anchor if anchor else ""}"'
        if not (ROOT / rel).exists():
            PROBLEMS.append(f"{path.relative_to(ROOT).as_posix()} links to {target}, which doesn't exist")
        kind = "tree" if (ROOT / rel).is_dir() else "blob"
        return f'href="{REPO}/{kind}/main/{html.escape(rel)}{"#" + anchor if anchor else ""}" rel="noopener"'

    return re.sub(r'href="([^"]*)"', fix, body)


def github_slug(value, separator="-"):
    value = re.sub(r"<[^>]+>", "", value).strip().lower()
    value = re.sub(r"[^\w\- ]", "", value)
    return value.replace(" ", separator)


def first_paragraph(text):
    for block in re.split(r"\n\s*\n", text):
        block = block.strip()
        if block and not block.startswith(("#", "[", "|", ">", "-", "*", "```")):
            return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", block.replace("\n", " "))
    return ""


def changelog_html(sol, routes):
    if not sol.changelog.exists():
        return ""
    text = sol.changelog.read_text(encoding="utf-8").replace("\r\n", "\n")
    start = text.find("\n## ")
    tmp = OUT / ".tmp-changelog.md"
    tmp.write_text(text[start + 1:] if start >= 0 else text, encoding="utf-8")
    try:
        out = render_markdown(tmp, f"{sol.key}/changes", routes, drop_title=False)
    finally:
        tmp.unlink()
    return out.replace("<hr />", "")


# ---------- Releases ----------

def releases(sol):
    """Releases published from this repository: the tags, with dates from the changelog."""
    tags = release.run(["git", "tag", "--list", f"{sol.key}/v*"]).stdout.split()
    dates = {}
    if sol.changelog.exists():
        dates = dict(re.findall(r"^## \[(\d+\.\d+\.\d+\.\d+)\] - (\d{4}-\d{2}-\d{2})", sol.changelog.read_text(encoding="utf-8"), re.M))
    stem = sol.short_name.replace(" ", "-")
    found = []
    for tag in tags:
        version = tag.split("/v", 1)[1]
        if not release.VERSION_RE.match(version):
            continue
        found.append({
            "version": version,
            "date": dates.get(version, ""),
            "page": f"{REPO}/releases/tag/{tag}",
            "managed": f"{REPO}/releases/download/{tag}/App-Base-{stem}-Managed-v{version}.zip",
            "unmanaged": f"{REPO}/releases/download/{tag}/App-Base-{stem}-v{version}.zip",
        })
    found.sort(key=lambda r: release.vtuple(r["version"]), reverse=True)
    return found


# ---------- Build ----------

def area_of(sol):
    if sol.rel == "core":
        return "core", "Core"
    top = sol.rel.split("/")[0]
    return top, AREAS.get(top, top.replace("-", " ").capitalize())


def build():
    config = json.loads((SITE / "modules.json").read_text(encoding="utf-8"))["modules"]
    solutions = release.all_solutions()
    by_key = {s.key: s for s in solutions}
    by_unique = {s.unique_name: s for s in solutions}
    missing = [k for k in config if k not in by_key]
    if missing:
        raise SystemExit(f"site/modules.json names modules that don't exist: {', '.join(missing)}")
    included = [by_key[k] for k in config]

    # Read every solution, so lookups and choices from modules the site doesn't show yet still get names.
    data = {s.key: extract.module(s.folder / "src") for s in solutions}
    owners = {}   # table logical name -> (module key, table)
    for s in sorted(solutions, key=lambda s: (s.layer[0], s.key not in config)):
        for t in data[s.key]["tables"]:
            if not t["extends"]:
                owners.setdefault(t["logical"], (s.key, t))
    for s in solutions:  # standard tables a module extends, such as Core's Person
        for t in data[s.key]["tables"]:
            owners.setdefault(t["logical"], (s.key, t))
    choices = {}  # choice name -> (module key, choice)
    for s in sorted(solutions, key=lambda s: s.layer[0]):
        for name, c in data[s.key]["choices"].items():
            choices.setdefault(name, (s.key, c))
    icons = {}
    for s in solutions:
        icons.update(data[s.key]["icons"])
    for s in solutions:  # each table's icon, as SVG
        for t in data[s.key]["tables"]:
            t["icon"] = icons.get(t["icon"]) if t["icon"] else None

    def table_ref(logical):
        if logical in owners:
            key, t = owners[logical]
            return {"title": t["title"], "module": key if key in config else None}
        return {"title": extract.STANDARD_TABLES.get(logical, logical), "module": None}

    # Routes for links inside Markdown: docs pages, and each included module's folder and files.
    routes = {f"docs/{name}.md": f"docs/{name}" for name, _ in DOCS}
    for path in sorted((ROOT / "docs" / "crosswalks").glob("*.md")):
        routes[f"docs/crosswalks/{path.stem}.md"] = f"docs/crosswalks/{path.stem}"
    for s in included:
        routes[s.rel] = s.key
        routes[f"{s.rel}/DESIGN.md"] = s.key
        routes[f"{s.rel}/CHANGELOG.md"] = f"{s.key}/changes"

    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "data").mkdir(parents=True)

    modules, search, module_pages = [], [], {}
    for s in included:
        cfg = config[s.key]
        d = data[s.key]
        area, area_title = area_of(s)
        own = {t["logical"] for t in d["tables"]}
        used_choices = set()
        for t in d["tables"]:
            for c in t["columns"]:
                if c.get("choice"):
                    used_choices.add(c["choice"])
                    key, choice = choices.get(c["choice"], (None, None))
                    if choice:
                        c["choiceTitle"] = choice["title"]
                        c["choiceModule"] = key if key in config else None
                        c["options"] = choice["options"]
        rels = []
        for r in d["relationships"]:
            if r["column"] in extract.SYSTEM_COLUMNS or (r["from"] not in own and r["to"] not in own):
                continue
            rels.append({**r, "fromRef": table_ref(r["from"]), "toRef": table_ref(r["to"])})
        external = sorted(n for n in used_choices if n not in d["choices"] and n in choices)
        # Icons for the tables in other modules that this module's lookups point to, for the diagram.
        external_icons = {r["to"]: owners[r["to"]][1]["icon"] for r in rels
                          if r["to"] not in own and r["to"] in owners and owners[r["to"]][1]["icon"]}
        app = d["app"]
        if app:
            for g in app["groups"]:
                for item in g["items"]:
                    if item.get("table"):
                        ref = table_ref(item["table"])
                        item["title"] = item["title"] or (owners[item["table"]][1]["plural"] if item["table"] in owners else ref["title"])
                        item["module"] = s.key if item["table"] in own else ref["module"]
                        item["icon"] = owners[item["table"]][1]["icon"] if item["table"] in owners else None
                        if item["table"] not in owners:  # a standard table, perhaps under another name, such as Account as Manufacturers
                            item["standardTitle"] = ref["title"]
        design = s.folder / "DESIGN.md"
        requires = []
        for unique, version in sorted(s.requires.items()):
            dep = by_unique.get(unique)
            meets = [r for r in (dep.released_versions() if dep else []) if release.vtuple(r) >= release.vtuple(version)]
            requires.append({"title": dep.short_name if dep else unique, "module": dep.key if dep and dep.key in config else None,
                             "version": meets[0] if meets else version})
        used_by = sorted(o.short_name for o in solutions if s.unique_name in o.requires)
        module_data = {
            "key": s.key,
            "tables": d["tables"],
            "relationships": rels,
            "externalIcons": external_icons,
            "choices": [{**c, "module": s.key} for c in d["choices"].values()],
            "externalChoices": [{**choices[n][1], "module": choices[n][0] if choices[n][0] in config else None,
                                 "moduleTitle": by_key[choices[n][0]].short_name} for n in external],
            "app": app,
            "design": render_markdown(design, s.key, routes) if design.exists() else "",
            "changelog": changelog_html(s, routes),
        }
        module_pages[s.key] = module_data
        (OUT / "data" / f"{s.key}.js").write_text(
            f"AFD.loaded({json.dumps(s.key)},{json.dumps(module_data, ensure_ascii=False, separators=(',', ':'))});\n", encoding="utf-8")

        rel_list = releases(s)
        icon_table = owners.get(cfg.get("icon", ""), (None, {}))[1]
        modules.append({
            "key": s.key, "title": s.short_name, "unique": s.unique_name, "summary": cfg.get("summary", ""),
            "area": area, "areaTitle": area_title, "layer": s.layer[1], "version": s.version, "path": s.rel,
            "icon": icon_table.get("icon"),
            "releases": rel_list, "requires": requires, "usedBy": used_by,
            "library": f"{LIBRARY}#{cfg['library']}" if cfg.get("library") else None,
            "crosswalk": f"docs/crosswalks/{cfg['crosswalk']}" if cfg.get("crosswalk") else None,
            "sampleData": (s.folder / "sample-data").exists(),
            "appDescription": app["description"] if app else "",
            "counts": {"tables": len(d["tables"]), "columns": sum(len(t["columns"]) for t in d["tables"]),
                       "choices": len(d["choices"]), "forms": sum(len(t["forms"]) for t in d["tables"]),
                       "views": sum(len(t["views"]) for t in d["tables"]),
                       "described": sum(1 for t in d["tables"] for c in t["columns"] if c["description"])},
        })
        for t in d["tables"]:
            search.append(["table", t["title"], t["logical"], s.key, f"{s.key}/tables/{t['logical']}", ""])
            for c in t["columns"]:
                search.append(["column", c["title"], c["logical"], s.key, f"{s.key}/tables/{t['logical']}:col-{c['logical']}", t["title"]])
        for c in d["choices"].values():
            search.append(["choice", c["title"], c["name"], s.key, f"{s.key}/choices:{c['name']}", ""])

    docs = []
    for name, summary in DOCS:
        path = ROOT / "docs" / f"{name}.md"
        title = re.search(r"^# (.+)$", path.read_text(encoding="utf-8"), re.M).group(1)
        docs.append({"route": f"docs/{name}", "title": title, "summary": summary, "html": render_markdown(path, f"docs/{name}", routes)})
    for path in sorted((ROOT / "docs" / "crosswalks").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        title = re.search(r"^# (.+)$", text, re.M).group(1)
        docs.append({"route": f"docs/crosswalks/{path.stem}", "title": title, "summary": first_paragraph(re.sub(r"\A# .*\n", "", text)),
                     "crosswalk": True, "html": render_markdown(path, f"docs/crosswalks/{path.stem}", routes)})

    check_site(modules, module_pages, docs)
    if PROBLEMS:
        raise SystemExit("The site has problems to fix:\n" + "\n".join(f"- {p}" for p in PROBLEMS))
    not_shown = sorted(s.short_name for s in solutions if s.key not in config)
    if not_shown:
        print(f"{len(not_shown)} solutions aren't on the site yet; add one to site/modules.json to show it.")

    site = {"repo": REPO, "library": LIBRARY, "built": datetime.date.today().isoformat(),
            "modules": modules, "docs": docs, "search": search}
    page = (SITE / "index.html").read_text(encoding="utf-8")
    page = page.replace("/* site.css */", (SITE / "site.css").read_text(encoding="utf-8"))
    page = page.replace("/* app.css */", (SITE / "app.css").read_text(encoding="utf-8"))
    page = page.replace("/* app.js */", (SITE / "app.js").read_text(encoding="utf-8"))
    page = page.replace("{/* site data */}", json.dumps(site, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
    (OUT / "index.html").write_text(page, encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    size = sum(p.stat().st_size for p in OUT.rglob("*") if p.is_file())
    print(f"Built {len(modules)} modules and {len(docs)} docs into {OUT.relative_to(ROOT).as_posix()}/ ({size // 1024} KB)")


def check_site(modules, module_pages, docs):
    """Every link inside the site goes to a page that exists, and every anchor to an id on it."""
    pages = {d["route"]: d["html"] for d in docs}
    tables = {}
    for m in modules:
        pages[m["key"]] = module_pages[m["key"]]["design"]
        pages[f"{m['key']}/changes"] = module_pages[m["key"]]["changelog"]
        tables[m["key"]] = {t["logical"] for t in module_pages[m["key"]]["tables"]}

    def exists(route):
        if route in pages or route in ("", "docs"):
            return True
        key, _, rest = route.partition("/")
        if key not in tables:
            return False
        tab, _, logical = rest.partition("/")
        return rest in ("tables", "choices", "app") or (tab == "tables" and logical in tables[key])

    for route, body in pages.items():
        for href in re.findall(r'href="#([^"]*)"', body):
            target, _, anchor = html.unescape(href).partition(":")
            if not exists(target):
                PROBLEMS.append(f"#{route} links to #{target}, which isn't a page")
            elif anchor and target in pages and f'id="{anchor}"' not in pages[target]:
                PROBLEMS.append(f"#{route} links to #{target}:{anchor}, which isn't an anchor on that page")

    listed = {name for name, _ in DOCS}
    for path in sorted((ROOT / "docs").glob("*.md")):
        if path.stem not in listed:
            PROBLEMS.append(f"docs/{path.name} isn't in the DOCS list in .scripts/site/build.py")


def serve(port=4331):
    import functools
    import http.server
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(OUT))
    print(f"Serving http://localhost:{port}/ (Ctrl+C to stop)")
    http.server.ThreadingHTTPServer(("127.0.0.1", port), handler).serve_forever()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build the docs site into _site/.")
    parser.add_argument("--serve", action="store_true", help="serve _site/ after building")
    args = parser.parse_args()
    build()
    if args.serve:
        serve()
