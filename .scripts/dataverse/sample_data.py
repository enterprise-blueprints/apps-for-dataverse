"""Edit a module's sample data: sample-data/data.zip (data.xml, data_schema.xml, [Content_Types].xml) and the
sample-data/schema.xml copy of its schema.

    from sample_data import SampleData, field
    sd = SampleData("compliance-security/investigations/sample-data")
    sd.drop_fields(["appbase_screeningstatus"])
    sd.remap("appbase_casestatus", {147130000: 147130002})
    rid = sd.stable_id("judicial-action/1")
    sd.add_records("appbase_investigationjudicialaction", "Investigation Judicial Action", [
        sd.record(rid, field("appbase_name", "Indictment - James Martinez"), field("appbase_actiondate", "2026-04-14T00:00:00.0000000Z"))])
    sd.schema_add_table("appbase_investigationjudicialaction", "Investigation Judicial Action", 10921, [
        ("Name", "appbase_name", "string"), ("Action Date", "appbase_actiondate", "datetime")])
    sd.save()

Then load it with `pac data import --data <folder>/data.zip --environment <url>`. The import upserts by record ID,
so give new records stable IDs (stable_id) and it can be rerun. It never deletes: delete a record you moved or
removed in each environment yourself. See docs/building.md.
"""
import re
import uuid
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path


def esc(v):
    return str(v).replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")


def field(name, value, lookup=None, lookup_name=None):
    """A field in a record. For a lookup, give the target table and the target record's name."""
    out = f'        <field name="{name}" value="{esc(value)}"'
    if lookup:
        out += f' lookupentity="{lookup}"'
    if lookup_name:
        out += f' lookupentityname="{esc(lookup_name)}"'
    return out + " />\n"


class SampleData:
    def __init__(self, folder):
        self.folder = Path(folder)
        with zipfile.ZipFile(self.folder / "data.zip") as z:
            self.files = {n: z.read(n) for n in z.namelist()}
        raw = self.files["data.xml"].decode("utf-8")
        self.crlf = "\r\n" in raw
        self.data = raw.replace("\r\n", "\n")
        self.schema = self.files["data_schema.xml"].decode("utf-8").replace("\r\n", "\n")
        self.owner = self._find_owner()

    # Reading

    def records(self, entity):
        """{record id: {field name: Element}} for one table."""
        root = ET.fromstring(self.data)
        for e in root.findall("entity"):
            if e.get("name") == entity:
                return {r.get("id"): {f.get("name"): f for f in r.findall("field")} for r in e.find("records")}
        return {}

    def find(self, entity, name_prefix, name_field="appbase_name"):
        """The ID of the one record whose name starts with name_prefix."""
        found = [i for i, f in self.records(entity).items() if f.get(name_field) is not None and f[name_field].get("value").startswith(name_prefix)]
        if len(found) != 1:
            raise SystemExit(f"{len(found)} {entity} records start with '{name_prefix}'")
        return found[0]

    def _find_owner(self):
        m = re.search(r'<field name="ownerid" value="([^"]+)" lookupentity="systemuser" lookupentityname="([^"]*)" />', self.data)
        b = re.search(r'<field name="owningbusinessunit" value="([^"]+)" lookupentity="businessunit" lookupentityname="([^"]*)" />', self.data)
        return (m[1], m[2], b[1], b[2]) if m and b else None

    # Building records

    @staticmethod
    def stable_id(key, namespace="appbase/sample/"):
        """The same ID every run, so a rerun import updates the record instead of adding another."""
        return str(uuid.uuid5(uuid.NAMESPACE_URL, namespace + key))

    def owner_fields(self, when):
        """createdby, ownerid and the rest, copied from the user who owns the file's other records."""
        if not self.owner:
            raise SystemExit("No owner found in data.xml to copy.")
        user, user_name, bu, bu_name = self.owner
        return (field("createdby", user, "systemuser", user_name) + field("createdon", when) +
                field("modifiedby", user, "systemuser", user_name) + field("modifiedon", when) +
                field("ownerid", user, "systemuser", user_name) + field("owningbusinessunit", bu, "businessunit", bu_name) +
                field("owninguser", user, "systemuser") + field("statecode", 0) + field("statuscode", 1))

    def record(self, record_id, *fields, entity=None, when="2026-01-01T00:00:00.0000000Z"):
        """A record with its fields and owner fields. Pass entity to add the primary key field too.
        A lookup to a user (systemuser) only loads where that user exists, so leave those out."""
        key = field(f"{entity}id", record_id) if entity else ""
        return f'      <record id="{record_id}">\n' + key + "".join(fields) + self.owner_fields(when) + "      </record>\n"

    # Changing data

    def add_records(self, entity, display, records):
        """Add records to a table, creating its block in name order if the file has none."""
        body = "".join(records)
        start = self.data.find(f'<entity name="{entity}"')
        if start >= 0:
            end = self.data.index("    </records>", start)
            self.data = self.data[:end] + body + self.data[end:]
        else:
            block = f'  <entity name="{entity}" displayname="{display}">\n    <records>\n{body}    </records>\n    <m2mrelationships />\n  </entity>\n'
            self.data = self._insert_sorted(self.data, entity, block)
        print(f"added {len(records)} {entity} records")

    def add_fields(self, record_id, *fields):
        """Add fields to an existing record."""
        i = self.data.index(f'<record id="{record_id}">')
        j = self.data.index("      </record>", i)
        self.data = self.data[:j] + "".join(fields) + self.data[j:]

    def delete_record(self, record_id):
        i = self.data.index(f'<record id="{record_id}">')
        i = self.data.rindex("\n", 0, i) + 1
        j = self.data.index("</record>\n", i) + len("</record>\n")
        self.data = self.data[:i] + self.data[j:]

    def drop_fields(self, names):
        """Remove columns from every record and from the schema, such as after deleting the columns."""
        pattern = "|".join(re.escape(n) for n in names)
        self.data = re.sub(rf'[ \t]*<field name="({pattern})" [^\n]*/>\n', "", self.data)
        self.schema = re.sub(rf'[ \t]*<field [^\n]*name="({pattern})"[^\n]*/>\n', "", self.schema)

    OWNER_FIELDS = ("ownerid", "owningbusinessunit", "owninguser", "owningteam")

    def organization_owned(self, entity):
        """Remove the owner columns from one table's records and schema: an organization-owned table has none,
        and pac data import fails schema validation when they're listed."""
        pattern = "|".join(self.OWNER_FIELDS)
        for attr, field_re in (("data", rf'[ \t]*<field name="({pattern})" [^\n]*/>\n'),
                               ("schema", rf'[ \t]*<field [^\n]*name="({pattern})"[^\n]*/>\n')):
            text = getattr(self, attr)
            start = text.find(f'<entity name="{entity}"')
            if start < 0:
                continue
            end = text.index("</entity>", start)
            setattr(self, attr, text[:start] + re.sub(field_re, "", text[start:end]) + text[end:])

    def remap(self, name, mapping):
        """Change a choice column's values, {old: new}, in every record."""
        for old, new in mapping.items():
            self.data = self.data.replace(f'<field name="{name}" value="{old}" />', f'<field name="{name}" value="{new}" />')

    # Schema

    @staticmethod
    def _schema_field(display, name, kind, lookup=None):
        out = f'      <field displayname="{display}" name="{name}" type="{kind}"'
        if lookup:
            out += f' lookupType="{lookup}"'
        if kind == "guid":
            return out + ' primaryKey="true" />\n'
        return out + (' customfield="true"' if name.startswith("appbase_") else "") + " />\n"

    STANDARD = [("Created By", "createdby", "entityreference", "systemuser"), ("Created On", "createdon", "datetime"),
                ("Modified By", "modifiedby", "entityreference", "systemuser"), ("Modified On", "modifiedon", "datetime"),
                ("Owner", "ownerid", "owner"), ("Owning Business Unit", "owningbusinessunit", "entityreference", "businessunit"),
                ("Owning User", "owninguser", "entityreference", "systemuser"), ("Status", "statecode", "state"),
                ("Status Reason", "statuscode", "status")]

    def schema_add_table(self, entity, display, type_code, fields):
        """Add a table to the schema. fields are (display name, logical name, type[, lookup target]) with types such as
        string, datetime, optionsetvalue and entityreference. The primary key and owner fields are added for you.
        type_code is the table's ObjectTypeCode in the dev environment."""
        if f'<entity name="{entity}"' in self.schema:
            print(f"schema already has {entity}")
            return
        rows = [self._schema_field(*f) for f in [(display, f"{entity}id", "guid")] + list(fields) + self.STANDARD]
        rows.sort(key=lambda r: re.search(r'displayname="([^"]+)"', r)[1])
        block = (f'  <entity name="{entity}" displayname="{display}" etc="{type_code}" primaryidfield="{entity}id" '
                 f'primarynamefield="appbase_name" disableplugins="false">\n    <fields>\n' + "".join(rows) +
                 "    </fields>\n    <relationships />\n  </entity>\n")
        self.schema = self._insert_sorted(self.schema, entity, block)

    def schema_add_fields(self, entity, fields):
        """Add columns to a table already in the schema, in display name order."""
        start = self.schema.index(f'<entity name="{entity}"')
        a = self.schema.index("    <fields>\n", start) + len("    <fields>\n")
        b = self.schema.index("    </fields>", start)
        rows = set(re.findall(r"      <field [^\n]*\n", self.schema[a:b])) | {self._schema_field(*f) for f in fields}
        rows = sorted(rows, key=lambda r: re.search(r'displayname="([^"]+)"', r)[1])
        self.schema = self.schema[:a] + "".join(rows) + self.schema[b:]

    # Saving

    @staticmethod
    def _insert_sorted(text, entity, block):
        names = re.findall(r'\n  <entity name="([^"]+)"', text)
        following = next((n for n in names if n > entity), None)
        i = text.index(f'\n  <entity name="{following}"') + 1 if following else text.rindex("</entities>")
        return text[:i] + block + text[i:]

    def save(self):
        """Write data.zip and schema.xml, after checking both parse."""
        ET.fromstring(self.data)
        ET.fromstring(self.schema)
        enc = lambda s: (s.replace("\n", "\r\n") if self.crlf else s).encode("utf-8")
        self.files["data.xml"], self.files["data_schema.xml"] = enc(self.data), enc(self.schema)
        with zipfile.ZipFile(self.folder / "data.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for name in ("[Content_Types].xml", "data.xml", "data_schema.xml"):
                if name in self.files:
                    z.writestr(name, self.files[name])
        (self.folder / "schema.xml").write_bytes(self.files["data_schema.xml"])
        print(f"saved {self.folder / 'data.zip'} and schema.xml")
