---
name: change-a-module
description: Use when adding, changing or removing tables, columns, choices, forms, views, navigation, security roles or sample data in this repository's Dataverse solutions (Core, Shared features, foundation solutions or domain modules), or when porting a record from the Enterprise Blueprints library into a module. Covers the dev environment loop, the order for removals, and the changelog, docs and docs site that go with each change.
---

# Changing a module

Read these before starting, and follow them:

- `docs/building.md` covers the workflow and the order for removals. Its scripts are in `.scripts/dataverse`.
- `docs/dataverse-notes.md` covers how Dataverse behaves and the mistakes already made. Read the sections that fit the change. The `dataverse-notes` skill says how to add to it.
- `docs/design-conventions.md` covers layering, names, column types, choices, people as contacts and security roles.
- `docs/releasing.md` covers the changelog and versions.

## Steps

1. **Plan, then ask.** List the tables, columns (names, types, required), choices and values the change needs, following the conventions.
   - Straight ports of existing components can go ahead.
   - New tables, columns and choices go to the maintainer for review before they're built.
   - Prefer a Core choice when its values fit.
   - Say which changes are breaking.
   - For a whole module, foundation or Shared feature, write a proposal in `docs/proposals/`, laid out like the ones there, and link it from the backlog. Start from the library's `data/*.json`: compare the record's fields across every domain that uses it, and read its requirements and controls, not only its list of fields. Look for changes the library should make too, and list them.
   - When a flow stamps the moment something happened, make the column a DateTime. A flow's "today" is the UTC date, so a date-only column can be a day off. Due dates worked out from another date stay date-only.
2. **Find the environment** where the solution is unmanaged: CORE for Core, FEATURES for Shared features, FOUNDATION for foundation solutions, DOMAINS for domain modules. URLs are in `.config/environments.json`. Use `pac` with `--environment <url>`.
3. **Change the schema** with a short script in the session's scratch folder that imports `.scripts/dataverse/dv.py` and `schema.py`, with `Dataverse("<ENV>", solution="<unique name>")`. After adding lookups, run `schema.remove_shells()`.
   - When a lookup on a shared table points at a case whose name is sensitive, add it with `secure=True` and a field security profile. See "Hiding links to sensitive cases" in `docs/building.md`.
   - To put a list or a tab of a Shared feature's records on a case's form, use `forms.add_tab()` and `forms.subgrid_section()`, with the view's ID from the feature's own `src`. Do the same on every separate form other modules have for that case.
   - When the module has security roles (`src/Roles`), give each new table's privileges to the roles that need it with `schema.set_privileges()`. A new table under a case with an access team needs `schema.cascade_sharing()` on its relationship to the case. See "Security roles and access" in `docs/building.md`. After changing roles or cascades, run `python .scripts/dataverse/check_roles.py <module>` and add checks for anything new.
4. **Publish and sync** from the module folder, never from inside `src`:
   `pac solution publish` then `pac solution sync --solution-folder . --packagetype Both --async`. Do this before editing any file in `src`, or the import in step 6 can turn automatic numbers back off.
5. **Write forms, views and navigation** with `forms.py`. Add new tables to `AppModule.xml` and the site map, and to their `_managed` copies.
   - A table that only appears in a list on another record's form goes in `AppModule.xml` too, or New opens the full form instead of the quick create form.
   - Set each table's columns with `set_view_columns()`, for both the active view (0) and the associated view (2), which is the one lists on forms use.
   - Make each table searchable by its number and its people with `set_find_columns()`. A new table searches only its name.

   For a cloud flow, follow "Cloud flows" in `docs/building.md`: flows use Core's connection references, a new connector's reference goes in Core, and the maintainer picks a connection and turns the flow on after import.
6. **Build and import:** run `dotnet build`, `pac solution import --path bin/Debug/<project>.zip --async`, then `pac solution publish`.
7. **Sync again and read the whole diff.** Stage your own changes first, so the diff shows only the sync's. Put back flows it saved as turned on and any of Microsoft's own views it dropped. Check `src/Other/Solution.xml` for shell tables (`behavior="1"`) and for dependencies on solutions outside the layers below this one.
8. **For removals, follow the order in `docs/building.md`.**
   - For a column: take it off forms and views, import, then delete.
   - For a choice value: add the new values, remap the records, then delete the old values.
9. **Update the sample data** with `sample_data.py`, import it with `pac data import`, then spot-check the lookups. Where a rule makes the name, save the names it made back into the sample data.
10. **Write it down in the same commit.**
    - Add a `## Unreleased` entry in the module's `CHANGELOG.md`, marked **Breaking:** with upgrade steps when something is removed.
    - Update the module's `DESIGN.md` and `design/data-models/*.yaml`, plus the crosswalk and backlog where they mention the change.
    - Add anything new you learned about Dataverse to `docs/dataverse-notes.md`.
    - Don't change the version in `Solution.xml`; the release sets it. The exception: raise only Revision when a dev environment has the solution installed as managed and needs an upgrade.
11. **Rebuild the docs site** with `python .scripts/site/build.py` and fix anything it reports. Look at the module's pages, its Data model map and diagram, and each changed table, for blank icons and "No description yet". When the change adds a module the site should show, add it to `site/modules.json`; when it adds a doc to `docs/`, add it to `DOCS` in `.scripts/site/build.py`. See "The docs site" in `docs/building.md`.
12. **Commit locally.** Never push or publish a release without the maintainer's go-ahead.

## Checks before committing

- `git status --short` and `git status --ignored --porcelain`: everything you meant to add is staged, and nothing is hidden by `.gitignore`.
- `python .scripts/release.py check <module folder>` runs without new errors about layering or dependencies.
- Every changed XML file parses, and both copies of each form changed.
- `python .scripts/site/build.py` finishes without problems.
