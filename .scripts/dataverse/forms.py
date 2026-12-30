"""Write a module's form and view XML in its src folder, after `pac solution sync` has created the files.

    import forms as f
    src = "oversight/investigations/src"
    N, O = f.field("appbase_name", "Name"), f.field("ownerid", "Owner", "lookup")
    f.main_form(src, "appbase_InvestigationJudicialAction", [
        f.tab("tab_general", "General", [
            f.section("secActionInformation", "Action Information", [[N, O], [f.field("appbase_actiondate", "Action Date", "date"), None]]),
            f.section("secDetails", "Details", [[f.field("appbase_details", "Details", "memo")]], columns=1)])],
        header=f.field("appbase_prosecutivereferral", "Prosecutive Referral", "lookup"))

Each form is written twice, to <id>.xml and <id>_managed.xml, because the unpacked solution keeps both.
Files keep their byte order mark and line endings. Build and import the module afterwards, then sync.
See docs/building.md.
"""
import re
import uuid
from pathlib import Path

CONTROL = {
    "text": "{4273EDBD-AC1D-40d3-9FB2-095C621B552D}",
    "lookup": "{270BD3DB-D9AF-4782-9025-509E298DEC0A}",
    "choice": "{3EF39988-22BB-4F0B-BBBE-64B5A3748AEE}",
    "date": "{5B773807-9FB2-42DB-97C3-7A91EFF8ADFF}",
    "memo": "{E0DECE4B-6FC8-4A8F-A065-082708572369}",  # rich text columns get the rich text editor on their own
    "money": "{533B9E00-756B-4312-95A0-DC888637AC78}",
    "number": "{C6D124CA-7EDA-4A60-AEA9-7FB8D318B68F}",  # whole number
    "decimal": "{C3EFE0C3-0EC6-42BE-8349-CBD9079DFD8E}",
    "multichoice": "{4AA28AB7-9C13-4F57-A73D-AD894D048B5F}",
    "subgrid": "{E7A81278-8635-4D9E-8D4D-59480B391C5B}",
}


def new_id():
    return "{" + str(uuid.uuid4()).upper() + "}"


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def field(name, label, kind="text"):
    """A form field: logical name, label and control kind (text, lookup, choice, date, memo, money, number, decimal or multichoice)."""
    return (name, label, kind)


# Reading and writing files the way the unpacked solution has them

def _read(path):
    raw = Path(path).read_bytes()
    bom = raw.startswith(b"\xef\xbb\xbf")
    text = raw.decode("utf-8-sig")
    return text.replace("\r\n", "\n"), bom, "\r\n" in text


def _write(path, text, bom, crlf):
    if crlf:
        text = text.replace("\n", "\r\n")
    Path(path).write_bytes((b"\xef\xbb\xbf" if bom else b"") + text.encode("utf-8"))


def _pair(path):
    """A form file and its _managed copy."""
    p = Path(path)
    plain = p if not p.stem.endswith("_managed") else p.with_name(p.stem[:-8] + p.suffix)
    return [plain, plain.with_name(plain.stem + "_managed" + plain.suffix)]


def _forms(src, table, kind):
    return sorted(p for p in (Path(src) / "Entities" / table / "FormXml" / kind).glob("*.xml") if not p.stem.endswith("_managed"))


# Building blocks

def cell(f, indent):
    if f is None:
        return (f'{indent}<cell id="{new_id()}">\n{indent}  <labels>\n{indent}    <label description="" languagecode="1033" />\n'
                f'{indent}  </labels>\n{indent}</cell>\n')
    name, label, kind = f
    return (f'{indent}<cell id="{new_id()}" locklevel="0" colspan="1" rowspan="1">\n{indent}  <labels>\n'
            f'{indent}    <label description="{esc(label)}" languagecode="1033" />\n{indent}  </labels>\n'
            f'{indent}  <control id="{name}" classid="{CONTROL[kind]}" datafieldname="{name}" disabled="false" />\n{indent}</cell>\n')


def section(name, label, rows, columns=2):
    """rows is a list of rows, each a list of fields (None for an empty cell). columns is 1 or 2."""
    ind = " " * 16
    cols = "11" if columns == 2 else "1"
    out = (f'{ind}<section name="{name}" id="{new_id()}" IsUserDefined="0" showlabel="true" showbar="false" layout="varwidth" '
           f'celllabelalignment="Left" celllabelposition="Left" columns="{cols}" labelwidth="115">\n'
           f'{ind}  <labels>\n{ind}    <label description="{esc(label)}" languagecode="1033" />\n{ind}  </labels>\n{ind}  <rows>\n')
    for row in rows:
        out += f"{ind}    <row>\n" + "".join(cell(c, ind + "      ") for c in row) + f"{ind}    </row>\n"
    return out + f"{ind}  </rows>\n{ind}</section>\n"


def _grid_section(name, label, control_id, params):
    ind, c = " " * 16, " " * 22
    p = "".join(f"{c}      <{k}>{v}</{k}>\n" if v is not None else f"{c}      <{k} />\n" for k, v in params)
    return (f'{ind}<section name="{name}" id="{new_id()}" IsUserDefined="0" showlabel="true" showbar="false" layout="varwidth" '
            f'celllabelalignment="Left" celllabelposition="Left" columns="1" labelwidth="115">\n'
            f'{ind}  <labels>\n{ind}    <label description="{esc(label)}" languagecode="1033" />\n{ind}  </labels>\n{ind}  <rows>\n{ind}    <row>\n'
            f'{c}<cell id="{new_id()}" locklevel="0" colspan="1" rowspan="4">\n{c}  <labels>\n{c}    <label description="{esc(label)}" languagecode="1033" />\n{c}  </labels>\n'
            f'{c}  <control id="{control_id}" classid="{CONTROL["subgrid"]}" indicationOfSubgrid="true">\n{c}    <parameters>\n{p}{c}    </parameters>\n{c}  </control>\n{c}</cell>\n'
            f'{ind}    </row>\n{ind}    <row />\n{ind}    <row />\n{ind}    <row />\n{ind}  </rows>\n{ind}</section>\n')


GRID = [("RecordsPerPage", 4), ("AutoExpand", "Fixed"), ("EnableQuickFind", "false"), ("EnableViewPicker", "false"),
        ("EnableChartPicker", "false"), ("ChartGridMode", "Grid")]


def subgrid_section(name, label, relationship, target, view_id):
    """A section holding a subgrid of related records. Use the target table's associated view (view_id())."""
    return _grid_section(name, label, f"subgrid_{relationship}", GRID + [
        ("RelationshipName", relationship), ("TargetEntityType", target), ("ViewId", view_id), ("ViewIds", view_id)])


def access_team_section(name, label, template_id):
    """A section listing the users on the record's access team, for an access team template."""
    view = "{00000000-0000-0000-00AA-000010001212}"  # User Associated View
    return _grid_section(name, label, f"subgrid_{name}", GRID + [
        ("RelationshipName", None), ("TargetEntityType", "systemuser"), ("ViewId", view), ("ViewIds", view),
        ("TeamTemplateId", "{" + template_id.strip("{}") + "}")])


def tab(name, label, sections):
    return (f'        <tab name="{name}" id="{new_id()}" IsUserDefined="0" locklevel="0" showlabel="true">\n'
            f'          <labels>\n            <label description="{esc(label)}" languagecode="1033" />\n          </labels>\n'
            f'          <columns>\n            <column width="100%">\n              <sections>\n' + "".join(sections) +
            "              </sections>\n            </column>\n          </columns>\n        </tab>\n")


def _header_footer(header):
    ind = " " * 12
    cells = cell(None, ind) * 3
    if isinstance(header, list):  # up to three fields, left to right
        cells = "".join(cell(f, ind).replace(f'control id="{f[0]}"', f'control id="header_{f[0]}"', 1) for f in header)
        cells += cell(None, ind) * (3 - len(header))
    elif header:
        name, label, kind = header
        cells += cell((name, label, kind), ind).replace(f'control id="{name}"', f'control id="header_{name}"', 1)
    rows = lambda inner: f"        <rows>\n          <row>\n{inner}          </row>\n        </rows>\n"
    return (f'      <header id="{new_id()}" celllabelposition="Top" columns="111" labelwidth="115" celllabelalignment="Left">\n'
            + rows(cells) + "      </header>\n"
            f'      <footer id="{new_id()}" celllabelposition="Top" columns="111" labelwidth="115" celllabelalignment="Left">\n'
            + rows(cell(None, ind) * 3) + "      </footer>\n")


# Forms

def main_form(src, table, tabs, header=None):
    """Replace the tabs, header and footer of the table's main form, keeping its ID and everything else.
    header is one field, or a list of up to three."""
    form = _forms(src, table, "main")[0]
    body = "      <tabs>\n" + "".join(tabs) + "      </tabs>\n" + _header_footer(header)
    for path in _pair(form):
        text, bom, crlf = _read(path)
        # Drop the old header and footer, then swap the tabs for the new tabs, header and footer.
        # Anything else in the form, such as events, scripts and display conditions, stays.
        new = re.sub(r"      <(header|footer)[ >].*?      </\1>\n", "", text, flags=re.S)
        new = re.sub(r"      <tabs>.*?      </tabs>\n", lambda m: body, new, count=1, flags=re.S)
        assert "</tabs>" in new and new != text, f"no tabs found in {path}"
        _write(path, new, bom, crlf)
    print(f"main form: {table}")


def quick_create(src, table, display, fields):
    """Write the table's quick create form, one field per row. An existing form keeps its ID, so the
    import updates it instead of adding a second one."""
    existing = _forms(src, table, "quickCreate")
    form_id = re.search(r"<formid>([^<]+)", _read(existing[0])[0]).group(1) if existing else new_id().lower()
    ind = " " * 22
    rows = "".join(f'{" " * 20}<row>\n' + cell(f, ind) + f'{" " * 20}</row>\n' for f in fields)
    xml = f'''<?xml version="1.0" encoding="utf-8"?>
<forms xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <systemform>
    <formid>{form_id}</formid>
    <IntroducedVersion>1.0.0.0</IntroducedVersion>
    <FormPresentation>1</FormPresentation>
    <FormActivationState>1</FormActivationState>
    <form>
      <tabs>
        <tab id="{new_id()[1:-1]}" name="tab_1" showlabel="false">
          <labels>
            <label description="New Tab" languagecode="1033" />
          </labels>
          <columns>
            <column width="100%">
              <sections>
                <section id="{new_id()[1:-1]}" name="tab_1_column_1_section_1" columns="1" showlabel="true" showbar="false" IsUserDefined="0" labelwidth="130">
                  <labels>
                    <label description="New {esc(display)}" languagecode="1033" />
                  </labels>
                  <rows>
{rows}                  </rows>
                </section>
              </sections>
            </column>
          </columns>
        </tab>
      </tabs>
      <DisplayConditions Order="0" FallbackForm="true">
        <Everyone />
      </DisplayConditions>
    </form>
    <IsCustomizable>1</IsCustomizable>
    <CanBeDeleted>1</CanBeDeleted>
    <LocalizedNames>
      <LocalizedName description="Quick Create" languagecode="1033" />
    </LocalizedNames>
  </systemform>
</forms>'''
    folder = Path(src) / "Entities" / table / "FormXml" / "quickCreate"
    folder.mkdir(parents=True, exist_ok=True)
    for path in _pair(folder / f"{form_id}.xml"):
        _write(path, xml, True, False)
    print(f"quick create: {table}{' (kept its ID)' if existing else ''}")


def add_section_after(src, table, after, block):
    """Add a section (such as a subgrid_section) after the named section on the table's main forms."""
    name = re.search(r'section name="([^"]+)"', block).group(1)
    for form in _forms(src, table, "main"):
        for path in _pair(form):
            text, bom, crlf = _read(path)
            if f'name="{name}"' in text:
                print(f"  already there: {name} in {path.name}")
                continue
            i = text.index(f'name="{after}"')
            end = text.index("</section>", i) + len("</section>\n")
            _write(path, text[:end] + block + text[end:], bom, crlf)
            print(f"  added: {name} to {path.name}")


def add_tab(src, table, block, before=None):
    """Add a tab to the table's main forms, before the named tab or at the end."""
    name = re.search(r'<tab name="([^"]+)"', block).group(1)
    for form in _forms(src, table, "main"):
        for path in _pair(form):
            text, bom, crlf = _read(path)
            if f'name="{name}"' in text:
                print(f"  already there: {name} in {path.name}")
                continue
            at = next((m.start() for m in re.finditer(r"[ \t]*<tab [^>]*>", text) if before and f'name="{before}"' in m[0]), None)
            if at is None:
                at = text.rindex("\n", 0, text.rindex("</tabs>")) + 1
            _write(path, text[:at] + block + text[at:], bom, crlf)
            print(f"  added: {name} to {path.name}")


def add_row(src, table, section_name, fields):
    """Add a row of fields (None for an empty cell) at the end of a section on the table's main forms."""
    for form in _forms(src, table, "main"):
        for path in _pair(form):
            text, bom, crlf = _read(path)
            if any(f and f'datafieldname="{f[0]}"' in text for f in fields):
                print(f"  already there: {fields[0][0]} in {path.name}")
                continue
            at = text.index("</rows>", text.index(f'name="{section_name}"'))
            at = text.rindex("\n", 0, at) + 1
            ind = " " * 20
            _write(path, text[:at] + f"{ind}<row>\n" + "".join(cell(f, ind + "  ") for f in fields) + f"{ind}</row>\n" + text[at:], bom, crlf)
            print(f"  added: {fields[0][0]} to {path.name}")


def remove_field(src, table, name):
    """Take a column off the table's forms (leaving an empty cell) and views. Do this, build and import
    before deleting the column."""
    entities = Path(src) / "Entities" / table
    for path in list(entities.glob("FormXml/*/*.xml")):
        text, bom, crlf = _read(path)
        new = re.sub(r'(?P<i>[ \t]*)<cell id="(?P<id>[^"]+)"[^>]*>\s*<labels>(?:(?!</cell>).)*?</labels>\s*<control id="(header_)?' + re.escape(name) +
                     r'"[^>]*/>\s*</cell>\n',
                     lambda m: f'{m["i"]}<cell id="{m["id"]}">\n{m["i"]}  <labels>\n{m["i"]}    <label description="" languagecode="1033" />\n'
                               f'{m["i"]}  </labels>\n{m["i"]}</cell>\n', text, flags=re.S)
        if new != text:
            _write(path, new, bom, crlf)
            print(f"  removed from form: {path.name}")
    for path in entities.glob("SavedQueries/*.xml"):
        text, bom, crlf = _read(path)
        new = re.sub(r'[ \t]*<(cell|attribute|order) (name|attribute)="' + re.escape(name) + r'"[^>]*/>\n', "", text)
        if new != text:
            _write(path, new, bom, crlf)
            print(f"  removed from view: {path.name}")


# Views

def view_id(src, table, querytype=2):
    """The ID of the table's default view of a type: 0 for the active view, 2 for the associated view (subgrids)."""
    for path in (Path(src) / "Entities" / table / "SavedQueries").glob("*.xml"):
        text = _read(path)[0]
        if f"<querytype>{querytype}</querytype>" in text and (querytype != 0 or "<isdefault>1</isdefault>" in text):
            return re.search(r"<savedqueryid>([^<]+)", text).group(1)
    raise SystemExit(f"No view of type {querytype} for {table}")


def set_view_columns(src, table, querytype, columns, widths):
    """Set the columns of the table's default active view (0) or associated view (2)."""
    ln = table.lower()
    for path in (Path(src) / "Entities" / table / "SavedQueries").glob("*.xml"):
        text, bom, crlf = _read(path)
        if f"<querytype>{querytype}</querytype>" not in text or (querytype == 0 and "<isdefault>1</isdefault>" not in text):
            continue
        cells = "".join(f'          <cell name="{c}" width="{w}" />\n' for c, w in zip(columns, widths))
        # The row is named "result" in most views, but after the table in associated views.
        text, n = re.subn(r'(<row name="[^"]+" id="[^"]+">\n).*?(        </row>)', lambda m: m[1] + cells + m[2], text, count=1, flags=re.S)
        assert n, f"no columns found in {path}"
        m = re.search(r'(<entity name="' + ln + r'">\n)(.*?)(        </entity>)', text, re.S)
        inner = re.sub(r'\s*<attribute name="(?!' + ln + r'id")[^"]+" />', "", m[2]).rstrip("\n") + "\n"
        inner = inner.replace(f'<attribute name="{ln}id" />', f'<attribute name="{ln}id" />\n          <attribute name="appbase_name" />', 1)
        inner += "".join(f'          <attribute name="{c}" />\n' for c in columns if c != "appbase_name")
        _write(path, text[:m.start(2)] + inner + text[m.end(2):], bom, crlf)
        print(f"view {querytype}: {path.name}")


def set_find_columns(src, table, columns):
    """Set the columns that searching the table's lists and lookups looks in: Name, then these. Lookups match on the name they show."""
    for path in (Path(src) / "Entities" / table / "SavedQueries").glob("*.xml"):
        text, bom, crlf = _read(path)
        if "<querytype>4</querytype>" not in text:
            continue
        rows = "".join(f'            <condition attribute="{c}" operator="like" value="{{0}}" />\n' for c in ["appbase_name", *columns])
        text, n = re.subn(r'(<filter type="or" isquickfindfields="1">\n).*?(          </filter>)', lambda m: m[1] + rows + m[2], text, count=1, flags=re.S)
        assert n, f"no search columns found in {path}"
        _write(path, text, bom, crlf)
        print(f"search: {path.name}")


def rename_views(src, table, old, new):
    """Rename a table's system views, such as after rename_table(): 'Investigation Referral' to 'Agency Referral'."""
    for path in (Path(src) / "Entities" / table / "SavedQueries").glob("*.xml"):
        text, bom, crlf = _read(path)
        changed = re.sub(r'(<LocalizedName description="[^"]*?)' + re.escape(old), lambda m: m[1] + new, text)
        if changed != text:
            _write(path, changed, bom, crlf)
