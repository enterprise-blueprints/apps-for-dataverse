# Versions and releases

[Backlog](backlog.md) · [Design conventions](design-conventions.md) · [Building and changing modules](building.md)

Each solution is versioned and released on its own, as a GitHub release with a managed and an unmanaged package. This page sets the rules, and [`.scripts/release.py`](../.scripts/release.py) carries out the mechanical steps. The process is new and can change as we learn what works.

## Versions

Every solution has a four-part version in its `src/Other/Solution.xml`: Major.Minor.Build.Revision.

| Part | Goes up when | Example |
| --- | --- | --- |
| Major | The maintainer makes a public release, a milestone meant for agencies to adopt. | A module's first public release |
| Minor | The release adds, changes or removes something, such as a table, a column, a form, a view or a flow, including breaking changes. | Adding the complainant tables, or removing the intake's reporter fields |
| Build | The release only fixes things. | Correcting a view's columns |
| Revision | A managed copy in a dev environment needs an upgrade between releases. | Removing a component from a managed install in APP BASE - DOMAINS |

**Versions change at release, not while work is in progress.** Between releases, `Solution.xml` keeps the last release's version.

**Major goes up only for a public release, when the maintainer asks for it.** Working releases happen often, and a breaking change in one of them raises Minor, so several breaking changes don't add up to several major versions between public releases. Dataverse doesn't mind: a managed upgrade from 2.1 to 2.2 removes a column just as one to 3.0 would. Each breaking change is still marked **Breaking:** in the changelog and the release notes, with what an installation loses and what to do before upgrading.

The release script works out the version from the Unreleased section. Any Added, Changed or Removed entry raises Minor, **Breaking:** ones included, and Fixed alone raises Build. `--major` raises Major instead, for a public release. `--version` sets an exact version.

The one change between releases is Revision. When a dev environment has the solution installed as managed and needs an upgrade, raise Revision in `Solution.xml`. The release keeps any version that's higher than the computed one, so it never falls below what a dev environment has installed. That's why Core is at 1.3.0.0 and Knowledge Management at 1.9.0.0 ahead of their releases: dev environments installed those versions as managed.

A new unique name makes Dataverse treat the solution as a different one. Hiring, Learning, Contact Center and Adjudication each have a breaking entry saying so. Whether that release raises Major is the maintainer's call, as for any other release.

## Changelog

Each solution has a `CHANGELOG.md` in the [Keep a Changelog](https://keepachangelog.com/en/1.0.0/) format.

- Add entries under `## Unreleased` as the work happens, in the same commit as the change, grouped under Added, Changed, Removed or Fixed.
- Mark breaking changes with **Breaking:** and say what an existing installation loses or must do.
- When the release needs another solution's version installed first, such as Core, say so in the entry.
- Only a release turns `## Unreleased` into `## [version] - date`. Never write a dated section by hand.

## Dependencies and release order

A solution's `Solution.xml` lists the other solutions it requires, with the version installed in the dev environment it was exported from. A managed package can't install until those versions, or later ones, are installed.

- Release in layer order: Core first, then Shared features, then foundation solutions, then domain modules.
- A solution can only require released versions. If it requires a dev build, such as Core 1.2.1.1, release that solution first. Or install a released version in the dev environment and sync again, so the requirement changes.
- Requirements follow the [layering rule](design-conventions.md#small-modules-in-layers). The release check fails a domain module that requires another domain module, or a Shared feature that requires another Shared feature.

## Releasing a solution

Run these from the repository root.

1. **Check.** `python .scripts/release.py check <folder>` changes nothing. Add `--major` for a public release. It confirms these:
   - The version is above the last release.
   - The Unreleased section has entries.
   - The module has no uncommitted changes.
   - Every required solution sits in a lower layer and has a released version that's high enough.

   `python .scripts/release.py status` lists every solution with its version, last release, next version and Unreleased entries.
2. **Prepare.** `python .scripts/release.py prepare <folder>`, with `--major` for a public release, does these:
   - Works out the version and runs the checks.
   - Sets the version in `Solution.xml`.
   - Stamps the changelog with the version and today's date.
   - Builds the Release packages into `.releases/<module>/v<version>/`, named `App-Base-<Name>-Managed-v<version>.zip` and `App-Base-<Name>-v<version>.zip`, along with `release-notes.md`. The notes hold the changelog section, the required solutions and which package to use.
   - Stages the changelog and `Solution.xml`.

   `.releases/` is ignored by git.
3. **Commit.** Commit as `Release <Name> v<version>`.
4. **Push.** The maintainer decides when to push.
5. **Publish.** `python .scripts/release.py publish <folder>` runs after the push and only on the maintainer's go-ahead. It creates and pushes the tag `<module>/v<version>`, for example `investigations/v1.3.0.0`. Then it creates the GitHub release titled `<Name> <version>` with the notes and both packages.
6. **Check the docs site.** `publish` starts the Pages workflow, which deploys the site so the module's download button and the Requires box of modules that depend on it show the new release. Check that the run finished with `gh run list --workflow pages.yml --limit 1`. See [The docs site](building.md#the-docs-site).

The managed package is the one to install in test and production. The unmanaged package is for development environments that customize the solution.

## Later

- **Install packages:** Build a `pac package` bundle for each domain module, containing everything below it. Attach it to the module's release so an agency installs in one step. See [Installation](design-conventions.md#installation).
- **Release Manager:** The original project's Release Manager screen in `ui-tools` ran the same steps for a person clicking through them, and it pushed on its own. It stays for reference, and this page and the script replace it.
