# Enterprise Blueprints: Apps for Dataverse

Dataverse solutions for public sector agencies, continuing Microsoft's archived FAST project (microsoft/industry-apps). Each module serves a domain in the Enterprise Blueprints library.

- The solutions sit in four layers: `core/` is Core, `features/` holds the Shared features, and `foundation/` holds foundation solutions, which hold the records several domain modules in one business area share. The remaining top-level folders hold domain modules, grouped by business area, following the library's topics (`adjudication`, `oversight`, `public-services`, `workforce`, `financial`), with modules that match no library domain in `administrative` and `operations`. Each solution's unpacked source is in its `src` folder, with its `.cdsproj` alongside.
- `docs/backlog.md` lists what's next. `docs/design-conventions.md` sets the rules for tables, columns, choices and layering. `docs/building.md` gives the build workflow and its pitfalls. `docs/releasing.md` covers versions and changelogs. `docs/crosswalks/` compares modules with the library. `site/` and `.scripts/site/build.py` generate the docs site from the solution source; GitHub Pages deploys it on each push to `main` (see the end of `docs/building.md`).
- `docs/overview.md` sums up the goal, the approach and the progress. `docs/tracker.md` shows how far each domain and app has got. When one moves forward, edit `docs/tracker.csv` and run `.scripts/tracker.py`, which writes the page. `docs/handoff.md` says where the work stands on January 1, 2027: what to do next, what's untested, what's undecided and the release order. The build order is in `docs/proposals/patterns-and-build-order.md`.
- `docs/dataverse-notes.md` holds what we've learned about how Dataverse behaves. The `dataverse-notes` skill says when to read it and how to keep it up to date.
- To change a module, use the `change-a-module` skill.

Rules for working here:

- New tables, columns and choices go to the maintainer for review before they're built. Straight ports can go ahead.
- Each layer depends only on the layers below it, and domain modules never depend on each other.
- Every person is a Contact. The exception is lookups that record an app user's own action, which point to a user.
- Add each change to the module's `CHANGELOG.md` under `## Unreleased` in the same commit. Leave versions alone; the release sets them.
- Commit locally. Push and publish releases only when the maintainer says so.
