---
name: dataverse-notes
description: Use before writing a script, flow, import or test that touches Dataverse or Power Automate in this repository, when one of them fails or gives a result that doesn't make sense, and after working out something about how they behave. Finds what we've already learned and adds what's new to docs/dataverse-notes.md, so nobody has to work it out twice.
---

# Dataverse notes

`docs/dataverse-notes.md` holds what this project has learned about how Dataverse and Power Automate behave. This skill covers using the notes and keeping them right. To change a module, use the `change-a-module` skill, which has the steps.

## Before starting, or when something fails

1. Read the headings in `docs/dataverse-notes.md`, then the sections that fit the work: Calling the Web API, Solutions, syncs and imports, Tables and choices, Dates, Forms and views, Rules that run inside a save, Cloud flows, Roles and access teams, Sample data.
2. For an error, search the notes for a few words of its message.
3. If the notes don't cover it, check Microsoft's documentation, then try it on something throwaway.

## After learning something

Add it in the same commit as the work that taught it.

- **Add a note when** Dataverse did something its documentation doesn't say, an error's message pointed the wrong way, something failed without an error, or a fact took more than one try to find.
- **Leave out** what the documentation says plainly, what only matters to one module (its `DESIGN.md` has that), and anything not confirmed. If a cause is a guess, test it first, or say in the note that it's a guess.
- **Put it in one place:**

  | What it is | Where it goes |
  | --- | --- |
  | How Dataverse or Power Automate behaves | `docs/dataverse-notes.md` |
  | A step in changing a module | `docs/building.md` |
  | A rule for names, columns, choices, layers or people | `docs/design-conventions.md` |
  | Work still to do | `docs/backlog.md` |

- **Write it like the others:** a bold sentence saying what happens or what to do, then why, then the fix. Quote the error's own words, so a search finds it. Name the script that already handles it.
- **Change the note that's there** when it covers the same thing. Correct or delete one that turned out to be wrong, and tell the maintainer.
- **Prefer a fix to a note.** When a helper in `.scripts/dataverse` can stop the mistake, change the helper, and keep the note to a line.
- Leave out record contents, secrets, account names and environment URLs. The repository is public.

Run `python .scripts/site/build.py` afterwards. The docs site shows the page, and the build reports broken links.
