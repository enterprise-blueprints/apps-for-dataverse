"""Compare a library domain's data model with a module's tables.

Usage (from the repository root):
    python .scripts/crosswalk.py <name> --domain appeals --module adjudication/appeals
    python .scripts/crosswalk.py <name>            rerun, once docs/crosswalks/<name>.json exists
    python .scripts/crosswalk.py <name> --check    exit 1 if the generated part is out of date
    python .scripts/crosswalk.py --all --check     check every crosswalk

<name> is the crosswalk's file name in docs/crosswalks, usually the module's
folder name. The first run creates docs/crosswalks/<name>.json, which records
the domain, the module and the matches the maintainer has confirmed, and
docs/crosswalks/<name>.md with empty sections for the comparison.

Each run rewrites only the generated appendix of <name>.md, between the
crosswalk:begin and crosswalk:end markers. Everything above the markers is
written by hand and kept as it is.

The appendix compares, for each library entity, the module table that matches
it: which library fields the table has, which it lacks, which columns it adds,
whether the library's relationships exist as lookups and whether each
lifecycle's states appear in the table's status choices. A match comes from the
.json file when it's there, and is otherwise suggested from the table's name and
columns, and marked as a suggestion.

The .json file:

    {
      "domain": "us.federal.appeals",
      "module": "adjudication/appeals",
      "entities": {
        "Appeal": {"tables": ["appbase_courtcase"], "fields": {"docketNumber": "appbase_casenumber"}},
        "Fee": {"tables": []}
      }
    }

Entities are keyed by their title in the library. "tables" names one or more
tables by logical name, in the module or in a solution it depends on, such as
Core's appbase_document or the standard contact; an empty list means the module
has no table for it, and stops the script from suggesting one. "fields" pins a
library field to a column when their names differ too much to match on their
own; null means the module deliberately has no column for it.

The library's data is read from ../enterprise-blueprints.github.io/data, or from
the folder in --library or the BLUEPRINTS_DATA environment variable.
"""
import argparse
import difflib
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "site"))
import extract  # noqa: E402
import release  # noqa: E402

ROOT = release.ROOT
CROSSWALKS = ROOT / "docs" / "crosswalks"
BEGIN = "<!-- crosswalk:begin -->"
END = "<!-- crosswalk:end -->"

# Words that say how a field is stored rather than what it holds: receivedAt, Received Date and
# Received On all mean the same thing.
GENERIC = {"at", "on", "date", "time", "id", "is", "has", "flag", "the", "of"}
SIMILAR = 0.86       # how close two names must be to count as similar
SUGGEST = 0.55       # how good a table's score must be to be suggested
STATUS_WORDS = ("status", "stage", "state", "disposition", "decision", "result", "outcome")


# ---------- Reading the library ----------

def library_folder(arg):
    folder = Path(arg or os.environ.get("BLUEPRINTS_DATA") or ROOT.parent / "enterprise-blueprints.github.io" / "data")
    if not folder.is_dir():
        raise SystemExit(f"Can't find the library's data folder at {folder}. Pass --library or set BLUEPRINTS_DATA.")
    return folder


def load_domain(folder: Path, wanted: str):
    """A domain by id (us.federal.appeals), file name (federal-appeals) or short name (appeals)."""
    for path in sorted(folder.glob("*.json")):
        if path.name in ("shared.json",) or path.name.endswith(".schema.json"):
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        short = data.get("id", "").rsplit(".", 1)[-1]
        if wanted in (data.get("id"), path.stem, short):
            return data
    raise SystemExit(f"No library domain matches '{wanted}' in {folder}.")


def shared_keys(folder: Path):
    """Keys of the records the library's shared patterns and shared records define, such as messageId."""
    path = folder / "shared.json"
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    found = {}
    for pattern in data.get("patterns", []):
        if pattern.get("record", {}).get("key"):
            found[pattern["record"]["key"]] = pattern["title"]
    for record in data.get("records", []):
        if record.get("key"):
            found[record["key"]] = "Shared record"
    return found


# ---------- Reading the module ----------

class Tables:
    """The module's own tables, and every table in the solutions it depends on."""

    def __init__(self, sol):
        self.sol = sol
        self.solutions = [sol] + dependencies(sol)
        self.by_name = {}      # logical name -> table, with "solution" added
        self.own = []          # the module's own tables, the only ones a match is suggested from
        self.lookups = {}      # (table, column) -> set of target tables
        self.choices = {}      # global choice name -> choice
        for s in self.solutions:
            src = s.folder / "src"
            for choice in extract.global_choices(src).values():
                self.choices.setdefault(choice["name"], choice)
            for rel in extract.relationships(src):
                self.lookups.setdefault((rel["from"], rel["column"]), set()).add(rel["to"])
            for table in extract.tables(src, "appbase_"):
                table["solution"] = s.short_name
                known = self.by_name.get(table["logical"])
                if known is None:
                    self.by_name[table["logical"]] = table
                else:
                    # A module can add columns to a table from a layer below: keep the full table, with every column.
                    full, added = (table, known) if known["extends"] and not table["extends"] else (known, table)
                    have = {c["logical"] for c in full["columns"]}
                    full = dict(full, columns=full["columns"] + [c for c in added["columns"] if c["logical"] not in have])
                    self.by_name[table["logical"]] = full
                if s is sol and not table["standard"] and not table["extends"]:
                    self.own.append(table)

    def get(self, name):
        name = name.lower()
        if name in self.by_name:
            return self.by_name[name]
        if name in extract.STANDARD_TABLES:
            return {"logical": name, "title": extract.STANDARD_TABLES[name], "columns": [], "standard": True,
                    "extends": False, "solution": "Dataverse"}
        return None

    def options(self, col):
        if "options" in col:
            return col["options"]
        if col.get("choice") in self.choices:
            return self.choices[col["choice"]]["options"]
        return []


def dependencies(sol):
    """The solutions a solution requires, and the ones they require, nearest first."""
    by_unique = {s.unique_name: s for s in release.all_solutions()}
    found, queue = [], list(sol.requires)
    while queue:
        name = queue.pop(0)
        dep = by_unique.get(name)
        if dep and dep not in found and dep is not sol:
            found.append(dep)
            queue.extend(dep.requires)
    return found


# ---------- Matching names ----------

def words(name):
    """camelCase, Title Case and snake_case alike, as lowercase words."""
    name = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", name)
    return [w for w in re.split(r"[^A-Za-z0-9]+", name.lower()) if w]


def core(name):
    """A name without the words that only say how it's stored."""
    ws = words(name)
    kept = [w for w in ws if w not in GENERIC]
    return "".join(kept or ws)


def stem(word):
    for end in ("ing", "ure", "ion", "ed", "es", "s", "e"):
        if word.endswith(end) and len(word) - len(end) >= 4:
            return word[:-len(end)]
    return word


def forms(name):
    """A name three ways: all its words, without the storage words, and with each word stemmed,
    so disclosedAt and Disclosure Date meet."""
    ws = words(name)
    kept = [w for w in ws if w not in GENERIC] or ws
    return "".join(ws), "".join(kept), "".join(stem(w) for w in kept)


def column_names(col, table):
    """The ways a column can be named: its display name, and its logical name without the prefix
    and without the table's own name in front, as in appbase_investigationstatus."""
    names = [col["title"]]
    logical = re.sub(r"^[a-z0-9]+_", "", col["logical"])
    names.append(logical)
    stem_ = re.sub(r"^[a-z0-9]+_", "", table["logical"])
    title_stem = "".join(words(table.get("title", "")))
    for prefix in (stem_, title_stem):
        if prefix and logical.startswith(prefix) and len(logical) > len(prefix):
            names.append(logical[len(prefix):])
    return [forms(n) for n in names if n]


DATE_TYPES = ("Date only", "Date and time")
DATE_WORDS = {"at", "on", "date", "until", "from", "deadline", "start", "end"}


def is_date(field):
    """Whether a library field's name says it holds a date, as receivedAt and periodEnd do."""
    ws = words(field)
    return bool(ws) and ws[-1] in DATE_WORDS


def similarity(a, b):
    return difflib.SequenceMatcher(None, a, b).ratio()


def name_score(field, col, table):
    """1.0 for the same words, 0.99 for the same words apart from storage words such as Date,
    and less for names that are only alike. A field that names a key matches only by name."""
    full, kept, stemmed = forms(field)
    is_key = field.endswith("Id") and len(field) > 2
    best = 0.0
    for c_full, c_kept, c_stemmed in column_names(col, table):
        if c_full == full:
            return 1.0
        if c_kept == kept:
            best = max(best, 0.99)
        elif is_key:
            continue
        elif c_stemmed == stemmed:
            best = max(best, 0.95)
        elif len(kept) >= 4 and (c_kept.endswith(kept) or c_kept.startswith(kept)):
            best = max(best, 0.9)
        else:
            best = max(best, similarity(c_kept, kept))
    return best


def match_fields(entity, tables, catalog, entity_tables, pins):
    """For each library field, the column that holds it and how it was found."""
    found = {}
    used = set()
    columns = [(t, c) for t in tables for c in t["columns"]]
    for field in entity["fields"]:
        if field in pins:
            target = pins[field]
            if target is None:
                found[field] = (None, "none", None)
                continue
            hit = next(((t, c) for t, c in columns if c["logical"] == target.lower()), None)
            if not hit and target.lower() in extract.STANDARD_FIELD_TITLES and tables:
                # A column every table has, such as ownerid, which the solution source leaves out.
                hit = (tables[0], {"logical": target.lower(), "title": extract.STANDARD_FIELD_TITLES[target.lower()], "type": "Standard"})
            found[field] = (hit[1], "pinned", hit[0]) if hit else (None, "missing", target)
            if hit:
                used.add((hit[0]["logical"], hit[1]["logical"]))
            continue
        # A field named after another entity's key is a lookup to whichever table matches that entity.
        targets = entity_tables.get(field, set())
        if targets and field != entity["key"] and targets & {t["logical"] for t in tables}:
            found[field] = (None, "self", None)
            continue
        if targets:
            hit = next(((t, c) for t, c in columns
                        if catalog.lookups.get((t["logical"], c["logical"]), set()) & targets
                        and (t["logical"], c["logical"]) not in used), None)
            if hit:
                found[field] = (hit[1], "lookup", hit[0])
                used.add((hit[0]["logical"], hit[1]["logical"]))
                continue
        best, best_score = None, 0.0
        for t, c in columns:
            if (t["logical"], c["logical"]) in used:
                continue
            score = name_score(field, c, t)
            if score < 1.0 and is_date(field) != (c["type"] in DATE_TYPES):
                score -= 0.15  # a date field wants a date column, and other fields don't
            if score > best_score:
                best, best_score = (t, c), score
        if best and best_score >= SIMILAR:
            found[field] = (best[1], "name" if best_score >= 0.99 else "similar", best[0])
            used.add((best[0]["logical"], best[1]["logical"]))
        else:
            found[field] = (None, None, None)
    return found, used


def table_score(entity, table, catalog, entity_tables):
    """How well a table fits an entity: its name, then how many of the entity's fields it has."""
    title = words(table["title"])
    names = [" ".join(title[i:]) for i in range(len(title))]
    name_score = max(similarity(" ".join(words(entity["title"])), n) for n in names)
    found, _ = match_fields(entity, [table], catalog, entity_tables, {})
    fields = sum(1 for col, how, _ in found.values() if col) / max(len(entity["fields"]), 1)
    return 0.65 * name_score + 0.35 * fields, name_score


# ---------- The comparison ----------

def compare(domain, catalog, config, shared):
    tech = domain["referenceModels"]["technical"]
    entities = tech["entities"]
    by_title = {e["title"]: e for e in entities}
    by_key = {e["key"]: e for e in entities}
    pinned = config.get("entities", {})
    problems = []

    for title in pinned:
        if title not in by_title:
            problems.append(f"The library has no entity called {title}; the .json file still names it.")

    # Pinned matches first, so suggestions and lookups can use them.
    matches = {}
    for e in entities:
        entry = pinned.get(e["title"])
        if entry is None:
            continue
        tables = []
        for name in entry.get("tables", []):
            table = catalog.get(name)
            if table is None:
                problems.append(f"{e['title']}: no table called {name} in {catalog.sol.short_name} or the solutions it depends on.")
            else:
                tables.append(table)
        matches[e["key"]] = {"tables": tables, "how": "pinned"}

    # Suggest a table for the rest from the module's own tables, best fits first, one table per entity.
    def lookup_targets():
        return {key: {t["logical"] for t in m["tables"]} for key, m in matches.items() if m["tables"]}

    targets = lookup_targets()
    claimed = {t["logical"] for m in matches.values() for t in m["tables"]}
    candidates = []
    for e in entities:
        if e["key"] in matches:
            continue
        for t in catalog.own:
            if t["logical"] in claimed:
                continue
            score, name = table_score(e, t, catalog, targets)
            if score >= SUGGEST or name >= 0.9:
                candidates.append((score, e["key"], t))
    for score, key, table in sorted(candidates, key=lambda c: -c[0]):
        if key in matches or table["logical"] in claimed:
            continue
        matches[key] = {"tables": [table], "how": f"suggested ({score:.2f})"}
        claimed.add(table["logical"])
    for e in entities:
        matches.setdefault(e["key"], {"tables": [], "how": "none"})

    targets = lookup_targets()
    rows, used_columns = [], {}
    for e in entities:
        m = matches[e["key"]]
        pins = pinned.get(e["title"], {}).get("fields", {})
        for field in pins:
            if field not in e["fields"]:
                problems.append(f"{e['title']}: the library has no field {field}; the .json file still pins it.")
        fields, used = match_fields(e, m["tables"], catalog, targets, pins) if m["tables"] else ({}, set())
        for t in m["tables"]:
            used_columns.setdefault(t["logical"], set()).update(c for tl, c in used if tl == t["logical"])
        for field, (col, how, extra) in fields.items():
            if how == "missing":
                problems.append(f"{e['title']}: {field} is pinned to {extra}, which isn't a column of the matched tables.")
        rows.append({"entity": e, "tables": m["tables"], "how": m["how"], "fields": fields,
                     "shared": shared.get(e["key"])})

    # Relationships the library draws between two matched entities.
    relationships = []
    for rel in tech.get("relationships", []):
        parent, child = matches.get(rel["parent"]), matches.get(rel["child"])
        if not parent or not child or not parent["tables"] or not child["tables"]:
            continue
        parents = {t["logical"] for t in parent["tables"]}
        if parents & {t["logical"] for t in child["tables"]}:
            continue  # both entities live in the same table
        children = {t["logical"] for t in child["tables"]}
        has = any(catalog.lookups.get((t["logical"], c["logical"]), set()) & parents
                  for t in child["tables"] for c in t["columns"])
        reverse = not has and any(to & children for (frm, _), to in catalog.lookups.items() if frm in parents)
        relationships.append({"parent": by_key[rel["parent"]]["title"], "child": by_key[rel["child"]]["title"],
                              "field": rel["field"], "has": has, "reverse": reverse,
                              "child_tables": child["tables"], "parent_tables": parent["tables"]})

    # Lifecycles against the matched table's status choices.
    lifecycles = []
    for life in domain["referenceModels"].get("functional", {}).get("lifecycles", []):
        m = matches.get(life["entity"])
        choices = []
        for t in (m or {}).get("tables", []):
            for c in t["columns"]:
                if c["type"] in ("Choice", "Choices") and any(w in c["title"].lower() for w in STATUS_WORDS):
                    opts = catalog.options(c)
                    if opts:
                        choices.append((t, c, [o["label"] for o in opts]))
        states = [s["title"] for s in life["states"]]
        lifecycles.append({"life": life, "states": states, "choices": choices,
                           "tables": (m or {}).get("tables", [])})

    claimed = {t["logical"] for r in rows for t in r["tables"]}
    unmatched_tables = [t for t in catalog.own if t["logical"] not in claimed]
    return {"rows": rows, "relationships": relationships, "lifecycles": lifecycles,
            "unmatched_tables": unmatched_tables, "used_columns": used_columns, "problems": problems}


# ---------- Writing it down ----------

def count(n, one, many=None):
    return f"{n} {one if n == 1 else (many or one + 's')}"


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def table_names(tables, own_solution):
    names = []
    for t in tables:
        name = t["title"] or t["logical"]
        if t.get("solution") and t["solution"] != own_solution:
            name += f" ({t['solution']})"
        names.append(name)
    return ", ".join(names)


def state_match(state, labels):
    want = core(state)
    best = max(labels, key=lambda l: similarity(core(l), want), default=None)
    if best is not None and (core(best) == want or similarity(core(best), want) >= SIMILAR):
        return best
    return None


def render(name, domain, catalog, result, shared_count):
    sol = catalog.sol
    tech = domain["referenceModels"]["technical"]
    func = domain["referenceModels"].get("functional", {})
    rows = result["rows"]
    own_rows = [r for r in rows if not r["shared"]]
    shared_rows = [r for r in rows if r["shared"]]
    matched = [r for r in rows if r["tables"]]
    out = [BEGIN, "", "## Appendix: generated comparison", ""]
    out.append(f"Generated by `.scripts/crosswalk.py` from library domain `{domain['id']}` release {domain.get('release', '?')} "
               f"and module `{sol.unique_name}` {sol.version}. Don't edit this part: confirm or correct a match in "
               f"[{name}.json]({name}.json) and run `python .scripts/crosswalk.py {name}` again.")
    out.append("")
    out.append(f"The library describes {count(len(tech['entities']), 'entity', 'entities')}, {shared_count} of them from its shared patterns, "
               f"with {count(len(func.get('lifecycles', [])), 'lifecycle')} and {count(len(func.get('requirements', [])), 'requirement')}. "
               f"The module has {count(len(catalog.own), 'table')}. {count(len(matched), 'entity has', 'entities have')} a matching table: "
               f"{sum(1 for r in matched if r['how'] == 'pinned')} confirmed in the .json file and "
               f"{sum(1 for r in matched if r['how'].startswith('suggested'))} suggested from names and columns.")
    out.append("")
    out.append("A field is found by a pin in the .json file, by a lookup to the table that matches the entity it "
               "names, or by its name. \"~\" marks a name that is only similar.")
    out.append("")

    def entity_table(group):
        lines = ["| Library entity | Module table | Match | Fields found | Library fields not found |",
                 "| --- | --- | --- | --- | --- |"]
        for r in group:
            if not r["tables"]:
                continue
            found, missing = [], []
            for field, (col, how, _) in r["fields"].items():
                if col:
                    found.append(f"{field} → {col['title']}{' ~' if how == 'similar' else ''}")
                elif how == "none":
                    found.append(f"{field} → (no column, confirmed)")
                elif how == "self":
                    found.append(f"{field} → (the record itself)")
                else:
                    missing.append(field)
            how = "confirmed" if r["how"] == "pinned" else r["how"]
            lines.append(f"| {cell(r['entity']['title'])} | {cell(table_names(r['tables'], sol.short_name))} | {how} | "
                         f"{cell('; '.join(found) or '–')} | {cell(', '.join(missing) or '–')} |")
        return lines if len(lines) > 2 else []

    out += ["### Entities with a matching table", ""]
    lines = entity_table(own_rows)
    out += (lines or ["None yet."]) + [""]

    out += ["### Shared records", "",
            "These entities come from the library's shared patterns, which most domains use. They may belong in Core or a Shared feature rather than the module.", ""]
    lines = entity_table(shared_rows)
    if lines:
        out += lines + [""]
    unmatched_shared = [r for r in shared_rows if not r["tables"]]
    if unmatched_shared:
        out.append("No table: " + "; ".join(f"{r['entity']['title']} ({r['shared']})" for r in unmatched_shared) + ".")
        out.append("")

    out += ["### Library entities with no table", ""]
    missing = [r for r in own_rows if not r["tables"]]
    if missing:
        out.append("\"Confirmed\" means the .json file records that the module has no table for it; the others have no table the script could suggest.")
        out.append("")
        out += ["| Library entity | Fields | Note |", "| --- | --- | --- |"]
        for r in missing:
            note = "confirmed" if r["how"] == "pinned" else ""
            out.append(f"| {cell(r['entity']['title'])} | {cell(', '.join(r['entity']['fields']))} | {note} |")
    else:
        out.append("None.")
    out.append("")

    out += ["### Module columns with no library field", "",
            "Columns of the matched tables that no library field found. Some are the module's additions, some hold a library field under a name too different to match, which a pin in the .json file fixes.", ""]
    seen, lines = set(), []
    for r in matched:
        for t in r["tables"]:
            if t["logical"] in seen or not t["columns"]:
                continue
            seen.add(t["logical"])
            used = result["used_columns"].get(t["logical"], set())
            extra = [c["title"] for c in t["columns"] if c["logical"] not in used and c["logical"] != t.get("primary")]
            if extra:
                lines.append(f"| {cell(table_names([t], sol.short_name))} | {cell(', '.join(extra))} |")
    out += (["| Module table | Columns |", "| --- | --- |"] + lines) if lines else ["None."]
    out.append("")

    out += ["### Module tables with no library entity", ""]
    if result["unmatched_tables"]:
        out += ["| Module table | Columns | Description |", "| --- | --- | --- |"]
        for t in result["unmatched_tables"]:
            out.append(f"| {cell(t['title'])} (`{t['logical']}`) | {len(t['columns'])} | {cell(t.get('description', ''))} |")
    else:
        out.append("None.")
    out.append("")

    out += ["### Relationships", ""]
    rels = result["relationships"]
    if rels:
        has = [r for r in rels if r["has"]]
        reverse = [r for r in rels if r["reverse"]]
        lacking = [r for r in rels if not r["has"] and not r["reverse"]]
        out.append(f"Of the library's {count(len(rels), 'relationship')} between two matched entities, the module has {len(has)} as lookups, "
                   f"{len(reverse)} as lookups the other way round, and lacks {len(lacking)}.")
        out.append("")
        if reverse or lacking:
            out += ["| Library relationship | In the module |", "| --- | --- |"]
            for r in reverse:
                out.append(f"| {cell(r['child'])} → {cell(r['parent'])} (`{r['field']}`) | the other way round: "
                           f"{cell(table_names(r['parent_tables'], sol.short_name))} looks up "
                           f"{cell(table_names(r['child_tables'], sol.short_name))} |")
            for r in lacking:
                out.append(f"| {cell(r['child'])} → {cell(r['parent'])} (`{r['field']}`) | missing: "
                           f"{cell(table_names(r['child_tables'], sol.short_name))} has no lookup to "
                           f"{cell(table_names(r['parent_tables'], sol.short_name))} |")
            out.append("")
    else:
        out += ["No relationships between matched entities yet.", ""]

    out += ["### Lifecycles", ""]
    if not result["lifecycles"]:
        out += ["The domain has no lifecycles.", ""]
    for l in result["lifecycles"]:
        life = l["life"]
        out.append(f"**{life['title']}**: {', '.join(l['states'])}.")
        out.append("")
        if not l["tables"]:
            out += ["No table matches this lifecycle's entity.", ""]
            continue
        if not l["choices"]:
            out += [f"{table_names(l['tables'], sol.short_name)} has no status choice to compare.", ""]
            continue
        best = {}
        for t, c, labels in l["choices"]:
            hits = sum(1 for s in l["states"] if state_match(s, labels))
            rank = (hits, "status" in c["title"].lower())
            if t["logical"] not in best or rank > best[t["logical"]][0]:
                best[t["logical"]] = (rank, (t, c, labels))
        for _, (t, c, labels) in best.values():
            hits = {s: state_match(s, labels) for s in l["states"]}
            found = [f"{s} = {h}" if core(s) != core(h) else s for s, h in hits.items() if h]
            lacking = [s for s, h in hits.items() if not h]
            extra = [x for x in labels if x not in hits.values()]
            out.append(f"- {t['title']}, {c['title']}: has {', '.join(found) or 'none of the states'}"
                       f"{'; lacks ' + ', '.join(lacking) if lacking else ''}"
                       f"{'; adds ' + ', '.join(extra) if extra else ''}.")
        out.append("")

    if result["problems"]:
        out += ["### Problems in the .json file", ""] + [f"- {p}" for p in result["problems"]] + [""]

    out.append(END)
    return "\n".join(out) + "\n"


def skeleton(name, domain, sol):
    """A new crosswalk page, with the sections to write by hand above the generated part."""
    url = f"https://enterprise-blueprints.github.io/#{domain['id'].rsplit('.', 1)[-1]}"
    return f"""# Crosswalk: {domain['title']}

[Backlog](../backlog.md) · [Library domain]({url}) · [Module](../../{sol.rel})

Library domain `{domain['id']}`, release {domain.get('release', '?')} · Module `{sol.unique_name}` {sol.version}

This crosswalk compares the data model in the library's {domain['title']} domain with the tables in the {sol.short_name} module. The [generated comparison](#appendix-generated-comparison) at the end lists the facts; the sections above it record what they mean and what to do about them.

## Records that match

## In the library, not in the module

## In the module, not in the library

## Decisions this crosswalk raises

## Not compared yet

- The library's requirements and their acceptance criteria.
- Choice values beyond the status fields.
- The library's components and how the module's forms, views and app map to them.

"""


def run(name, args):
    config_path = CROSSWALKS / f"{name}.json"
    page = CROSSWALKS / f"{name}.md"
    config = json.loads(config_path.read_text(encoding="utf-8")) if config_path.exists() else {}
    if args.domain:
        config["domain"] = args.domain
    if args.module:
        config["module"] = args.module
    if not config.get("domain") or not config.get("module"):
        raise SystemExit(f"{config_path.relative_to(ROOT)} doesn't exist yet. Start with --domain and --module.")

    folder = library_folder(args.library)
    domain = load_domain(folder, config["domain"])
    sol = release.find(config["module"])
    config["domain"], config["module"] = domain["id"], sol.rel
    config.setdefault("entities", {})

    catalog = Tables(sol)
    shared = shared_keys(folder)
    shared_count = sum(1 for e in domain["referenceModels"]["technical"]["entities"] if e["key"] in shared)
    result = compare(domain, catalog, config, shared)
    generated = render(name, domain, catalog, result, shared_count)

    current = page.read_text(encoding="utf-8").replace("\r\n", "\n") if page.exists() else skeleton(name, domain, sol)
    if BEGIN in current and END in current:
        before, rest = current.split(BEGIN, 1)
        after = rest.split(END, 1)[1].lstrip("\n")
        updated = before + generated + (("\n" + after) if after else "")
    else:
        updated = current.rstrip("\n") + "\n\n" + generated

    if args.check:
        if updated != current or not config_path.exists():
            print(f"{page.relative_to(ROOT).as_posix()} is out of date. Run: python .scripts/crosswalk.py {name}")
            return False
        print(f"{page.relative_to(ROOT).as_posix()} is up to date.")
        return True

    ordered = {"_comment": config.get("_comment", "Confirmed matches for this crosswalk. See .scripts/crosswalk.py for the format."),
               "domain": config["domain"], "module": config["module"], "entities": config["entities"]}
    config_path.write_text(json.dumps(ordered, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    page.write_text(updated, encoding="utf-8", newline="\n")
    print(f"Wrote {page.relative_to(ROOT).as_posix()}")
    for p in result["problems"]:
        print(f"  {p}")
    suggested = [r["entity"]["title"] for r in result["rows"] if r["how"].startswith("suggested")]
    if suggested:
        print(f"  {len(suggested)} suggested matches to confirm in {config_path.name}: {', '.join(suggested)}")
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("name", nargs="?", help="the crosswalk's file name in docs/crosswalks, such as adjudication")
    parser.add_argument("--domain", help="the library domain, such as appeals or us.federal.appeals (first run only)")
    parser.add_argument("--module", help="the module's folder, such as adjudication/appeals (first run only)")
    parser.add_argument("--library", help="the library's data folder")
    parser.add_argument("--check", action="store_true", help="change nothing; exit 1 if the generated part is out of date")
    parser.add_argument("--all", action="store_true", help="every crosswalk that has a .json file")
    args = parser.parse_args()
    if args.all:
        names = [p.stem for p in sorted(CROSSWALKS.glob("*.json"))]
    elif args.name:
        names = [args.name]
    else:
        parser.error("give a crosswalk name, or --all")
    ok = all([run(n, args) for n in names])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
