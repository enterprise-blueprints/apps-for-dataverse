"""Read a solution's unpacked source into plain data for the docs site.

Everything comes from the solution's src folder, so the site always matches
what the solution installs: tables, columns, choices, relationships, forms,
views, icons and the app's site map.
"""
import re
import xml.etree.ElementTree as ET
from pathlib import Path

LANG = "1033"

# Friendly names for column types, keyed by (type, format).
TYPE_NAMES = {
    ("nvarchar", "text"): "Text",
    ("nvarchar", "url"): "URL",
    ("nvarchar", "phone"): "Phone",
    ("nvarchar", "email"): "Email",
    ("nvarchar", "textarea"): "Text area",
    ("ntext", "text"): "Multiple lines of text",
    ("ntext", "textarea"): "Multiple lines of text",
    ("ntext", "richtext"): "Rich text",
    ("datetime", "date"): "Date only",
    ("datetime", "datetime"): "Date and time",
    ("int", "duration"): "Duration",
    ("int", None): "Whole number",
    ("int", "none"): "Whole number",
    ("decimal", None): "Decimal",
    ("float", None): "Floating point",
    ("money", None): "Currency",
    ("picklist", None): "Choice",
    ("multiselectpicklist", None): "Choices",
    ("bit", None): "Yes/No",
    ("lookup", None): "Lookup",
    ("customer", None): "Customer",
    ("partylist", None): "Party list",
    ("image", None): "Image",
    ("file", None): "File",
    ("uniqueidentifier", None): "Unique identifier",
}

# Columns every table has. The site mentions them once instead of listing them.
SYSTEM_COLUMNS = {
    "createdby", "createdon", "createdonbehalfby", "importsequencenumber", "modifiedby",
    "modifiedon", "modifiedonbehalfby", "overriddencreatedon", "ownerid", "owningbusinessunit",
    "owningteam", "owninguser", "timezoneruleversionnumber", "utcconversiontimezonecode",
    "statecode", "statuscode", "exchangerate", "transactioncurrencyid", "versionnumber",
}

# Display names for standard Dataverse tables that modules point to.
STANDARD_TABLES = {
    "account": "Account", "contact": "Contact", "systemuser": "User", "team": "Team",
    "businessunit": "Business Unit", "transactioncurrency": "Currency", "lead": "Lead",
    "opportunity": "Opportunity", "incident": "Case", "product": "Product",
    "knowledgearticle": "Knowledge Article", "queue": "Queue", "email": "Email",
    "task": "Task", "appointment": "Appointment", "activitypointer": "Activity",
}

SUBGRID_CLASS = "{e7a81278-8635-4d9e-8d4d-59480b391c5b}"



def in_order(paths):
    """Sort paths the same way on every system: Windows ignores case, Linux doesn't."""
    return sorted(paths, key=lambda p: p.as_posix().casefold())

def read_xml(path: Path):
    return ET.fromstring(path.read_text(encoding="utf-8-sig"))


def text(el, path, default=""):
    found = el.find(path)
    return found.text.strip() if found is not None and found.text else default


def label(el, path):
    """The English description from a list of localized labels."""
    if el is None:
        return ""
    for item in el.findall(path):
        if item.get("languagecode") == LANG:
            return (item.get("description") or "").strip()
    return ""


# ---------- Icons ----------

SVG_NS = "http://www.w3.org/2000/svg"
SAFE_TAGS = {"svg", "path", "g", "circle", "rect", "ellipse", "line", "polyline", "polygon"}
SAFE_ATTRS = {"viewBox", "d", "cx", "cy", "r", "rx", "ry", "x", "y", "width", "height",
              "x1", "y1", "x2", "y2", "points", "transform", "fill-rule", "clip-rule",
              "fill", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin"}
COLOR_ATTRS = {"fill", "stroke"}


def clean_svg(source: str):
    """Keep only the shapes of an icon, so it can be drawn inline in the page's text color."""
    try:
        root = ET.fromstring(source)
    except ET.ParseError:
        return None

    def walk(el):
        tag = el.tag.split("}")[-1]
        if tag not in SAFE_TAGS:
            return ""
        def keep(k, v):
            if k in COLOR_ATTRS:  # draw in the page's text color, so icons follow the theme
                return "none" if v == "none" else "currentColor"
            return v
        drop = {"width", "height"} if tag == "svg" else set()
        attrs = " ".join(f'{k}="{keep(k, v)}"' for k, v in el.attrib.items()
                         if k in SAFE_ATTRS and k not in drop and "url(" not in v)
        inner = "".join(walk(child) for child in el)
        return f"<{tag}{' ' + attrs if attrs else ''}>{inner}</{tag}>"

    if root.tag.split("}")[-1] != "svg":
        return None
    svg = walk(root)
    return svg if "<path" in svg or "<circle" in svg or "<rect" in svg else None


def icons(src: Path):
    """SVG web resources by name."""
    found = {}
    folder = src / "WebResources"
    if not folder.exists():
        return found
    for meta in in_order(folder.glob("*.data.xml")):
        root = read_xml(meta)
        if text(root, "WebResourceType") != "11":
            continue
        name = text(root, "Name")
        file = folder / name
        if file.exists():
            svg = clean_svg(file.read_text(encoding="utf-8-sig", errors="replace"))
            if svg:
                found[name.lower()] = svg
    return found


# ---------- Choices ----------

def options(optionset):
    out = []
    for opt in optionset.findall("./options/option"):
        out.append({"value": int(opt.get("value")), "label": label(opt, "./labels/label")})
    return out


def global_choices(src: Path):
    found = {}
    folder = src / "OptionSets"
    if not folder.exists():
        return found
    for file in in_order(folder.glob("*.xml")):
        root = read_xml(file)
        name = root.get("Name")
        found[name.lower()] = {
            "name": name.lower(),
            "title": label(root, "./displaynames/displayname") or root.get("localizedName") or name,
            "description": label(root, "./Descriptions/Description"),
            "options": options(root),
        }
    return found


# ---------- Tables ----------

def relationships(src: Path):
    """One-to-many relationships: (referencing table, lookup column) -> referenced table."""
    found = []
    folder = src / "Other" / "Relationships"
    if not folder.exists():
        return found
    for file in in_order(folder.glob("*.xml")):
        for rel in read_xml(file).findall("EntityRelationship"):
            if text(rel, "EntityRelationshipType") != "OneToMany":
                continue
            found.append({
                "name": rel.get("Name"),
                "from": text(rel, "ReferencingEntityName").lower(),
                "column": text(rel, "ReferencingAttributeName").lower(),
                "to": text(rel, "ReferencedEntityName").lower(),
                "delete": text(rel, "CascadeDelete"),
            })
    return found


def column(attr):
    typ = text(attr, "Type")
    fmt = text(attr, "Format") or None
    name = text(attr, "LogicalName") or attr.get("PhysicalName").lower()
    col = {
        "logical": name,
        "schema": attr.get("PhysicalName"),
        "title": label(attr, "./displaynames/displayname") or attr.get("PhysicalName"),
        "type": TYPE_NAMES.get((typ, fmt)) or TYPE_NAMES.get((typ, None)) or typ,
        "required": {"required": "Required", "systemrequired": "Required", "recommended": "Recommended"}.get(text(attr, "RequiredLevel"), ""),
        "description": label(attr, "./Descriptions/Description"),
    }
    length = text(attr, "MaxLength")
    if length and typ in ("nvarchar", "ntext"):
        col["maxLength"] = int(length)
    if typ in ("picklist", "multiselectpicklist"):
        global_name = text(attr, "OptionSetName")
        if global_name:
            col["choice"] = global_name.lower()
        else:
            local = attr.find("optionset")
            if local is not None:
                col["options"] = options(local)
    if text(attr, "IsSecured") == "1":
        col["secured"] = True
    return col


def form_layout(path: Path, columns):
    """Tabs and sections of a main form, with the fields and related grids in each."""
    root = read_xml(path)
    form = root.find("./systemform/form")
    if form is None:
        return None
    titles = {c["logical"]: c["title"] for c in columns}
    tabs = []
    for tab in form.findall("./tabs/tab"):
        sections = []
        for section in tab.iter("section"):
            fields, grids = [], []
            for cell in section.iter("cell"):
                control = cell.find("control")
                if control is None:
                    continue
                classid = (control.get("classid") or "").lower()
                if classid == SUBGRID_CLASS:
                    target = text(control, "./parameters/TargetEntityType").lower()
                    grids.append({"table": target, "title": label(cell, "./labels/label")})
                elif control.get("datafieldname"):
                    field = control.get("datafieldname").lower()
                    if field not in fields:
                        fields.append(field)
            if not fields and not grids:
                continue
            sections.append({
                "title": label(section, "./labels/label") or section.get("name"),
                "fields": [{"logical": f, "title": titles.get(f, STANDARD_FIELD_TITLES.get(f, f))} for f in fields],
                "grids": grids,
            })
        if sections:
            tabs.append({"title": label(tab, "./labels/label") or tab.get("name"), "sections": sections})
    return {"title": label(root.find("./systemform"), "./LocalizedNames/LocalizedName"), "tabs": tabs}


STANDARD_FIELD_TITLES = {"ownerid": "Owner", "statuscode": "Status Reason", "statecode": "Status",
                         "createdon": "Created On", "modifiedon": "Modified On", "createdby": "Created By",
                         "modifiedby": "Modified By", "transactioncurrencyid": "Currency"}


def views(folder: Path, columns):
    """Public views (query type 0) with the columns they show."""
    titles = {c["logical"]: c["title"] for c in columns}
    found = []
    for file in in_order(folder.glob("*.xml")) if folder.exists() else []:
        query = read_xml(file).find("savedquery")
        if query is None or text(query, "querytype") != "0":
            continue
        cells = [c.get("name") for c in query.iter("cell")]
        found.append({
            "title": label(query, "./LocalizedNames/LocalizedName"),
            "default": text(query, "isdefault") == "1",
            "columns": [titles.get(c, STANDARD_FIELD_TITLES.get(c, c)) for c in cells if c],
        })
    found.sort(key=lambda v: (not v["default"], v["title"]))
    return found


def root_behaviors(src: Path):
    """How the solution includes each table: 0 means it owns the whole table, other values that it only refers to it."""
    xml = (src / "Other" / "Solution.xml").read_text(encoding="utf-8-sig")
    return {m.group(1).lower(): m.group(2) for m in re.finditer(r'<RootComponent type="1" schemaName="([^"]+)" behavior="(\d)"', xml)}


def tables(src: Path, prefix: str):
    found = []
    behaviors = root_behaviors(src)
    for entity_xml in in_order((src / "Entities").glob("*/Entity.xml")):
        root = read_xml(entity_xml)
        info = root.find("./EntityInfo/entity")
        schema = text(root, "Name")
        standard = not schema.lower().startswith(prefix)
        extends = behaviors.get(schema.lower(), "0") != "0"
        attrs = info.findall("./attributes/attribute") if info is not None else []
        cols = []
        for attr in attrs:
            logical = (text(attr, "LogicalName") or attr.get("PhysicalName")).lower()
            typ = text(attr, "Type")
            if logical in SYSTEM_COLUMNS or typ in ("primarykey", "owner", "state", "status"):
                continue
            if (standard or extends) and text(attr, "IsCustomField") != "1":
                continue
            cols.append(column(attr))
        if (standard or extends) and not cols:
            continue  # a table the solution only refers to
        cols.sort(key=lambda c: (c["logical"] != primary_name(info), c["title"].lower()))
        folder = entity_xml.parent
        main = [p for p in in_order((folder / "FormXml" / "main").glob("*.xml")) if not p.stem.endswith("_managed")] if (folder / "FormXml" / "main").exists() else []
        forms = [f for f in (form_layout(p, cols) for p in main) if f]
        found.append({
            "logical": schema.lower(),
            "schema": schema,
            "title": label(info, "./LocalizedNames/LocalizedName") if info is not None else schema,
            "plural": label(info, "./LocalizedCollectionNames/LocalizedCollectionName") if info is not None else "",
            "description": label(info, "./Descriptions/Description") if info is not None else "",
            "ownership": {"UserOwned": "User or team", "OrgOwned": "Organization"}.get(text(info, "OwnershipTypeMask"), text(info, "OwnershipTypeMask")) if info is not None else "",
            "icon": (text(info, "IconVectorName") or "").lower() if info is not None else "",
            "standard": standard,
            "extends": extends,
            "primary": primary_name(info),
            "columns": cols,
            "forms": forms,
            "views": views(folder / "SavedQueries", cols),
        })
    return found


def primary_name(info):
    if info is None:
        return ""
    for attr in info.findall("./attributes/attribute"):
        if text(attr, "DisplayMask").find("PrimaryName") >= 0:
            return text(attr, "LogicalName").lower()
    return ""


# ---------- App ----------

def app(src: Path):
    """The model-driven app: its name, description and site map groups."""
    module = next(iter(in_order((src / "AppModules").glob("*/AppModule.xml"))), None) if (src / "AppModules").exists() else None
    sitemap = next(iter(in_order((src / "AppModuleSiteMaps").glob("*/AppModuleSiteMap.xml"))), None) if (src / "AppModuleSiteMaps").exists() else None
    if not module and not sitemap:
        return None
    out = {"title": "", "description": "", "groups": []}
    if module:
        root = read_xml(module)
        out["title"] = label(root, "./LocalizedNames/LocalizedName")
        out["description"] = label(root, "./Descriptions/Description")
    if sitemap:
        for group in read_xml(sitemap).iter("Group"):
            items = []
            for sub in group.findall("SubArea"):
                title = next((t.get("Title") for t in sub.findall("./Titles/Title") if t.get("LCID") == LANG), "")
                if sub.get("Entity"):
                    items.append({"table": sub.get("Entity").lower(), "title": title})
                elif sub.get("Url"):
                    items.append({"url": True, "title": title or sub.get("Id")})
            title = next((t.get("Title") for t in group.findall("./Titles/Title") if t.get("LCID") == LANG), "")
            if items:
                out["groups"].append({"title": title, "items": items})
    return out


def module(src: Path, prefix: str = "appbase_"):
    """Everything the site shows for one solution, apart from its documents and releases."""
    return {
        "tables": tables(src, prefix),
        "choices": global_choices(src),
        "relationships": relationships(src),
        "icons": icons(src),
        "app": app(src),
    }
