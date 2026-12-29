# Building and changing modules

[Backlog](backlog.md) · [Design conventions](design-conventions.md) · [Versions and releases](releasing.md)

This page describes how a change gets from a decision to a commit: which environment to change, in what order, and the mistakes we've already made once. It's written for anyone building modules, people and coding agents alike. The [`change-a-module` skill](../.claude/skills/change-a-module/SKILL.md) points Claude Code here.

The scripts in [`.scripts/dataverse`](../.scripts/dataverse) carry out the steps:

| Script | What it does |
| --- | --- |
| `dv.py` | Calls the Dataverse Web API with an Azure CLI token, and retries when the network drops |
| `schema.py` | Creates tables, columns, lookups and choices, changes choice values, deletes columns and removes shell tables from a solution |
| `forms.py` | Writes main and quick create forms, subgrids, access team grids and view columns, and takes a column off forms and views |
| `sample_data.py` | Edits a module's `sample-data/data.zip` and `schema.xml` |
| `convert_dates.py` | Changes a solution's date-only columns to Date Only and converts the stored dates; run it by itself, as the [proposal](proposals/date-only-columns.md) describes |

Each script's docstring has an example. Write a short script for each change that imports them, and keep it out of the repository.

## Before you start

- **Check the conventions.** [Design conventions](design-conventions.md) covers layering, names, column types, choices and people. A straight port of something that exists can go ahead. New tables, columns and choices go to the maintainer for review first, with their names, types and choice values. Look in Core for a choice that fits before proposing a new one.
- **Know where the module is unmanaged.** A solution can only be changed where it's installed unmanaged:

  | Environment | Unmanaged there | Managed there |
  | --- | --- | --- |
  | CORE | Core | |
  | FEATURES | Shared features | Core |
  | FOUNDATION | Foundation solutions | Core, and the Shared features they use |
  | DOMAINS | Domain modules | Core, Shared features, foundation solutions |

- **Set up the tools.**
  - Install the [Power Platform CLI](https://learn.microsoft.com/power-platform/developer/cli/introduction) (`pac`). The Power Platform Tools extension for VS Code bundles one.
  - Install the Azure CLI, the .NET SDK and Python 3.
  - Sign in with `az login --tenant <tenant> --allow-no-subscriptions`. A 403 from the Web API usually means `az` is signed in to a different tenant.
  - Copy `.config/environments-template.json` to `.config/environments.json` and fill in the environment URLs. Git ignores that file.

## The loop

Run every command from the module's folder, the one with the `.cdsproj`.

1. **Change the schema in the dev environment.** Use `schema.py`, or the maker portal for a one-off. Every call goes into the module's solution. When the module has security roles, give each new table to the roles that need it; see [Security roles and access](#security-roles-and-access).
2. **Remove shell tables.** A lookup to Account, Contact, SystemUser or a Core table adds that table to the module's solution as a shell. Run `schema.remove_shells()` after adding lookups.
3. **Publish and sync.**

   ```
   pac solution publish --environment <url>
   pac solution sync --solution-folder . --packagetype Both --async --environment <url>
   ```

   The sync writes the new tables, columns, choices and default forms and views into `src`.
4. **Write forms, views and navigation in the repository.**
   - Use `forms.py` for forms, subgrids and views.
   - Add new tables to `src/AppModules/<app>/AppModule.xml` and to the site map in `src/AppModuleSiteMaps`. Both have a `_managed` copy to change too.
5. **Build, import and publish.**

   ```
   dotnet build
   pac solution import --path bin/Debug/<project>.zip --environment <url> --async
   pac solution publish --environment <url>
   ```

6. **Sync again and read the diff.** The sync brings some changes that aren't ours, such as `IsHidden`, `ImeMode`, `AppDefaultValue` and new site map subarea IDs. Accept them. Look for anything you didn't mean: a shell table, a lost form section, a dependency on another domain module.
7. **Update the sample data.** Use `sample_data.py`, then run `pac data import --data sample-data/data.zip --environment <url>`. Check a few records' lookups through the Web API afterwards.
8. **Write it down and commit.**
   - Add the change under `## Unreleased` in the module's `CHANGELOG.md`, and mark it **Breaking:** if an upgrade removes something.
   - Leave the version in `Solution.xml` alone, because the release sets it; see [Versions and releases](releasing.md).
   - Update the module's `DESIGN.md`, its `design/data-models` files, and the crosswalk and backlog where they mention the change. Rerun the module's [crosswalk script](#crosswalks) if it has one.
   - Commit all of it together.

## Security roles and access

Roles follow the [security roles convention](design-conventions.md#security-roles). Make them in the dev environment with `schema.py`, then publish and sync as in [the loop](#the-loop).

- **A role:** `schema.role(dv, "<Module> - <Job>", description)` creates it in the root business unit and returns its ID. `schema.set_privileges(dv, role_id, grants)` adds privileges, where `grants` is `{table schema name: {right: depth}}`. The rights are in `schema.RIGHTS`, and the depths are `schema.USER`, `BUSINESS_UNIT`, `PARENT_CHILD` and `ORGANIZATION`. Check that the role is in the solution, and add it with `schema.add_to_solution(dv, role_id, 20)` if it isn't.
- **Showing the app to a role:** associate the role with the app through `appmodules(<id>)/appmoduleroles_association/$ref`. The sync writes the mapping into both copies of `AppModule.xml`.
- **A case's access team:** `schema.enable_access_teams(dv, table)` turns on access teams for the table. `schema.access_team_template(dv, table, name, rights, description)` creates the template, with rights from `schema.READ`, `WRITE`, `APPEND` and `APPEND_TO`. `forms.access_team_section()` adds the grid that people use to add members.
- **Sharing the records under it:** `schema.cascade_sharing(dv, relationship)` makes a relationship cascade Share, Unshare and Reparent, so people on the parent's team get the child records. Share reaches the children that exist when someone joins the team. Reparent reaches the ones added later, and without it a new record on a shared case stays private to its owner. Set it on each relationship from the parent, and on the relationships below those to reach grandchildren.

Dataverse starts every new role with nine privileges of its own, such as reading plug-in steps and SharePoint documents. Leave them. The sync writes each role to `src/Roles/<name>.xml`, the template to `src/Other/Customizations.xml`, and the cascades to the relationship files.

### Testing roles

An administrator sees everything, so a role can only be tested as someone else. The test user is an application user: an app registration added to the environment, which needs no license.

- **Run the checks** with `python .scripts/dataverse/check_roles.py core` (in CORE) or `python .scripts/dataverse/check_roles.py investigations` (in DOMAINS, with Investigations' sample data); `appeals`, `courts` and `family` check the Adjudication foundation's roles with each module's, in DOMAINS with their sample data; `family` covers Court Case Management's family and probate tables, and `access` covers the foundation's appearances, interpreter and accommodation requests, access restrictions and internal notes. `workforce` checks the Workforce foundation's roles with Positions' and Personnel's, in DOMAINS with their sample data. `misconduct` and `eeo` check those modules' roles and access teams, in DOMAINS with their sample data. Each one gives the test user one role at a time and checks what it can read, create, change and delete, along with access teams and sharing. It ends with how many checks passed, and removes the records it made.
- **Run one set of checks at a time.** They all share one test user, and each one changes its roles. Don't load sample data while they run either, because some checks count records.
- **Dataverse can serve old privileges for a while** after a role changes, and the delay varies from call to call, so a check can be denied by a role that allows it. The old privileges can allow too much as well as too little. Wrap each check in `eventually()`, which retries it for up to 90 seconds and counts a denial only when three calls in a row give it, so one stale denial can't pass a role that allows too much. `set_roles` can also wait until a list of tables is readable.
- **When a module's roles change,** add checks for it to `check_roles.py`. `test_user.py` sets the test user's roles, adds it to access teams, shares records with it, and calls the Web API as it.
- **The test identity** is in `.config/test-identity.json`, which git ignores. To set one up, create an app registration and a client secret with the Azure CLI (`az ad app create`, `az ad sp create`, `az ad app credential reset`), and fill in a copy of `.config/test-identity-template.json`. `TestUser` adds it to each environment the first time. The secret expires, so make a new one with `az ad app credential reset` when it does.

## Cloud flows

A cloud flow is a solution component like a table: the sync writes it to `src/Workflows/<name>-<id>.json`, with a `.json.data.xml` beside it, and lists it in `Solution.xml` as type 29. Its connection goes through a connection reference, which the sync writes to `src/Other/Customizations.xml`. A connection reference names the connector but not the connection, so each environment picks its own connection on import.

- **Make it in the dev environment** with a short script that posts to `workflows` with `category` 5 and the flow's JSON in `clientdata`, as the Web API's [cloud flow docs](https://learn.microsoft.com/en-us/power-automate/manage-flows-with-code) describe. Post the connection reference to `connectionreferences` first. Send both with the solution header, as `Dataverse(..., solution=...)` does, so they land in the module. Then publish and sync as in [the loop](#the-loop). The maker portal's designer works too, and gives the same files.
- **Use Core's connection references.** Core holds one for each connector, named after it: `appbase_Dataverse` and `appbase_SharePoint`. Every module's flows use them, so an environment picks each connection once, when Core is installed. When a flow needs a connector Core doesn't have a reference for yet, add one to Core, and release Core before the module. Don't add references before a flow needs them, because importing Core asks for a connection for each one.
- **All flows run as the connection's user,** so that user needs the roles every module's flows need, and shares its request limits across them. A service account is the usual choice.
- **Name flows** `<Module> - <What it does>`, like roles.
- **A connection needs someone to sign in,** so a script can't make one. Importing in the maker portal asks for a connection for each connection reference, then turns the flows on. An import that can't do that, such as `pac solution import` into an environment with no connection, leaves them off: open the solution, pick a connection for each connection reference, and turn the flows on. Once there's a connection, a script can turn a flow on by setting its `statecode` to 1, which checks the flow the way the designer does. A flow runs as its connection's user, so choose one who has the rights the flow needs.
- **Records as action inputs are objects.** A bound or unbound action's record input, such as AddUserToRecordTeam's Record and TeamTemplate, takes an object like the Web API's, with the type and the ID: `{"@@odata.type": "Microsoft.Dynamics.CRM.teamtemplate", "teamtemplateid": "<id>"}`. A string like `teamtemplates(<id>)` fails with "not convertible to type/format 'Object'". Write the key `@@odata.type`, because a flow reads anything starting with `@` as an expression.
- **Double an apostrophe in a step's name** when an expression refers to it: `outputs('List_the_employee''s_assignments')`. A single one saves without a complaint, then the flow won't turn on ("Unable to parse template language expression").
- **A trigger doesn't carry the display names of lookups or choices.** `triggerOutputs()?['body/_appbase_employee_value@OData.Community.Display.V1.FormattedValue']` is empty, and nothing fails. Look the record up with a Get a row step and use its name.
- **Send null, not an empty string, to leave a lookup blank.** Write `@if(empty(...), null, concat(...))`, not `@{if(...)}`, which turns null into an empty string. Creating a record ignores the empty string, but updating one fails with "The supplied reference link -- -- is invalid".
- **A flow that checks for a record before creating it needs to run one at a time.** Two quick changes start two runs, and both find nothing. Set the trigger's `runtimeConfiguration` to `{"concurrency": {"runs": 1, "maximumWaitingRuns": 100}}`.
- **After changing a column's type or behavior, turn the flows that write to it off and on again.** The Dataverse connector remembers the old type, so a flow that's on keeps sending values the old way and fails, such as a time in a Date Only column ("Cannot convert the literal ... to the expected type 'Edm.Date'").
- **A flow's runs are in the `flowruns` table,** with each run's status and any error, so a script can check a run without opening the portal.
- **Test what the flow does,** not only that it saved. `check_roles.py investigations` assigns the test user to a case and checks that the assignment flow gives it the case, then ends the assignment and checks that the case goes away. It skips that check while the flow is off.

## Removing things

Order matters, and getting it wrong either fails or loses data.

- **A column:**
  1. Take it off every form and view with `forms.remove_field()`.
  2. Build, import and publish.
  3. Delete it with `schema.delete_column()`. Deleting a lookup also deletes its relationship.
  4. Sync.
  5. Drop it from the sample data with `SampleData.drop_fields()`.
- **A choice value:**
  1. Add any new values (`schema.add_option`).
  2. Move records off the old values (`schema.remap_choice`).
  3. Delete the old values (`schema.delete_option`), then order the rest (`schema.order_options`).
  4. Remap the sample data too (`SampleData.remap`).

  Dataverse keeps a deleted value's number on records it missed, with no label. The changelog entry should tell upgraders which values to move before they upgrade.
- **A record moved to another table:** The data import adds and updates records but never deletes them. Delete the old records in each environment yourself.
- **A whole module:** Export the solution first as a backup, and check that nothing outside it depends on it. Delete the app and site map, take every field but Name off the forms and publish. Then delete the tables, repeating until none are left, because they refer to each other. Delete the choices, icons and the solution last. Deleting only the solution leaves its tables and data behind.
- **A table that's still used:** If another solution depends on it, the delete fails. Check `src/Other/Solution.xml` in the other modules first.

## Things that have gone wrong

- **Binding a global choice by name fails** with "Guid should contain 32 digits". Bind it by its MetadataId, which `schema.choice()` does.
- **`RemoveSolutionComponent` needs the table's MetadataId,** not the solution component's ID. `schema.remove_shells()` handles this.
- **Syncing from inside `src` fails** with "file being used by another process", because the shell holds the folder open. A failed sync can leave `src` half empty, and the next sync then fails with a versioning error. Run `git checkout -- src` and sync again from the module folder.
- **A reference that's still in use blocks an import.** For example, a subgrid on another table's form stops the import with "dependent component does not exist" once its table moves elsewhere. Remove the reference first.
- **Two columns don't fit every form.** `forms.section()` makes two columns unless told otherwise, and Dataverse rejects that on quick create and card forms. Pass `columns=1` there.
- **Changing the schema during an import** makes one of them fail. Wait for the import to finish before running a script that changes tables, or a sync.
- **A new environment refuses `--async` imports at first,** with "Async operations are currently disabled". Import without `--async` until it accepts them.
- **Every form has two files,** `<id>.xml` and `<id>_managed.xml`. Change both; the `forms.py` helpers do.
- **A form rewritten under a new ID adds a second form** instead of replacing the first. `forms.quick_create()` keeps the existing ID, and `forms.main_form()` keeps the file.
- **Renaming a table doesn't rename its views.** The system views keep names like "Active Investigation Referrals". Use `forms.rename_views()`.
- **New choice values continue the module's series,** 147130xxx. Values only need to be unique within one choice, but continuing the series avoids confusion. Check `src/OptionSets` for the highest value in use.
- **The import can lose a record and still say "Data import is complete"** when the connection drops. Look for "Completed Importing 5 of 6" in its output, and run it again. It updates records by ID, so running it twice is safe.
- **A lookup to a user in sample data doesn't load** in another environment, because the user doesn't exist there. The import drops it without an error, so leave those lookups out.
- **The data import fills some lookups in a second pass,** when the target record comes later in the file. Its log shows "queued for second pass updates", and that's normal.
- **Metadata calls time out now and then.** `dv.py` retries them. A retried call sometimes went through the first time, so make scripts safe to rerun. The `schema.py` helpers check before they create.
- **A script that runs longer than an hour outlives its token,** and Dataverse answers 401. `dv.py` gets a new token after 45 minutes, and once more on a 401.
- **Access team templates are solution components.** They land in `src/Other/Customizations.xml`, and a form's access team grid refers to the template by ID. Removing a record's last team member deletes that record's team.
- **Cascaded access doesn't show in the Share dialog.** Dataverse records it as inherited access, which neither the dialog nor `RetrieveSharedPrincipalsAndAccess` lists. Query `principalobjectaccessset` for the record and look at `inheritedaccessrightsmask` to see it.
- **`AddPrivilegesRole` never removes a privilege.** `schema.set_privileges()` uses it, so rerunning it with fewer rights leaves the old ones. Take a privilege away in the role editor or with `RemovePrivilegeRole`.
- **An access team template is component type 511,** not 92. A template created with the solution header is already in the solution.
- **An activity table has no privileges of its own,** so `set_privileges()` fails with "No such privileges" for one such as Core's Action Item. Activities use the shared Activity privileges.
- **A managed install can't move to a lower version.** A dev environment with Core installed as managed at 1.3.0.0 can't take 1.2.1.1 back. See [Versions and releases](releasing.md#versions).
- **A new choice value doesn't show in reads until it's published.** `GlobalOptionSetDefinitions` returns the published values, so a script that adds values with `schema.add_option()` and then orders them with `schema.order_options()` has to order them from the values it added, not from a fresh read.
- **A view made through the Web API needs the table's type code in its layout.** A `savedqueries` record's `layoutxml` must have `<grid name="resultset" object="<ObjectTypeCode>" ...>`, or Dataverse answers "The required attribute 'object' is missing."
- **Sharing a record only reaches tables a role already covers.** A user on a case's access team sees the records under it only if one of their roles has at least User-depth Read on those tables. A module whose records judges or other staff read through the case team needs a role that gives them those privileges.
- **A user joins an access team only with every right the template gives.** `AddUserToRecordTeam` fails with "The user can't be added to the team because the user doesn't have the \"prvWrite...\" privilege" when none of the user's roles holds one of the template's rights on the table, at User depth or more. A role whose holders join a case's team needs Write on cases even when they only read the case. In `check_roles.py`, add the test user to a team after giving it the roles being checked, so the join is tested too.
- **A sync can delete `src` partway.** When a shell's working directory was inside the module's `src`, `pac solution sync` deleted the folder's files, failed, and then couldn't run again because `src/Other/Solution.xml` was gone. Restore the folder with `git checkout -- <module>/src`, then sync again from the module folder; the sync brings back everything in the dev environment, including what wasn't committed yet. Run each sync from a shell outside `src`.
- **An organization-owned table's sample records have no owner.** `pac data import` fails its schema check for a table such as Case Type when the records carry owner fields. Call `SampleData.organization_owned()` on it after adding records.
- **A `.gitignore` rule can hide new files.** A rule for `design` once hid new data model files. After committing, check `git status --ignored` for files you expected to add.

## Sample data

- Sample records are fictional. Agencies, vendors and people use made-up names, and records use stable IDs (`SampleData.stable_id`) so imports can be rerun.
- A module's sample data may refer to Core's records, such as contacts, accounts, locations and judicial districts. Add what's missing to Core's sample data, not to the module's.
- A record about a person in a role refers to a Contact. See [People are contacts](design-conventions.md#people-are-contacts).

## Crosswalks

A crosswalk compares a library domain's data model with a module's tables. Each one in `docs/crosswalks/` is a page with two parts. The sections at the top are written by hand and record what the comparison means and what was decided. The appendix at the end is generated by [`.scripts/crosswalk.py`](../.scripts/crosswalk.py) from the library's `data/*.json` and the module's `src` folder. For each library entity, it shows the matching table, the fields that table has and lacks, the columns it adds, the library's relationships that exist as lookups, and whether the lifecycle states appear in the table's status choices.

- **To start a crosswalk,** run `python .scripts/crosswalk.py adjudication --domain appeals --module adjudication/appeals`. This creates `adjudication.md`, with empty sections to write by hand and the generated appendix, and `adjudication.json`. The appendix suggests a table for each entity from the names and columns, and marks it as a suggestion.
- **To confirm a match,** add it to the `.json` file. A table match goes under the entity's title in `entities`, with `"tables": []` when the module has no table for it. A field pin goes under `fields`, for a column whose name is too far from the library's to match, such as `sentAt` and Referral Date. The format is at the top of the script. Then run `python .scripts/crosswalk.py adjudication` again. It rewrites only the appendix, between the `crosswalk:begin` and `crosswalk:end` markers.
- **After changing a module or updating the library,** rerun the module's crosswalk. `python .scripts/crosswalk.py --all --check` changes nothing and lists the crosswalks that are out of date. The Pages workflow can't run it, because the library's data is in another repository: the script reads `../public-sector-blueprints/data`, or the folder in `--library` or `BLUEPRINTS_DATA`.
- **The appendix lists facts, not judgments.** A field that matches only by a similar name is marked "~", and a suggested table may be wrong. Decide fit, differences and what to build in the hand-written sections, and take new tables and columns to the maintainer first.

## The docs site

The docs site shows every module's tables, columns, choices, relationships, forms, views and app navigation, along with its design notes, changelog, downloads and these docs. [`.scripts/site/build.py`](../.scripts/site/build.py) generates it from each module's `src` folder, so it always matches what the solution installs.

- The site is published at https://enterprise-blueprints.github.io/apps-for-dataverse/. The [Pages workflow](../.github/workflows/pages.yml) builds and deploys it on every push to `main`, and builds it as a check on pull requests.
- `python .scripts/site/build.py` builds the site into `_site/`, which git ignores. Open `_site/index.html` in a browser, or add `--serve` to serve it at http://localhost:4331/.
- `site/` holds the page, its script and its styles. `site.css` is a copy of the library site's stylesheet, so the two sites look alike; put this site's own styles in `app.css`.
- The build needs the `markdown` package: `pip install -r site/requirements.txt`.

### Keeping it current

Most of the site comes straight from the source, so changing a module changes its pages. These are the parts that need a person:

- **After changing a module,** rebuild locally and look at its pages before you push: the Data model map and diagram, each changed table, and its Choices and App tabs. A new table with no icon shows a blank badge, and a table or column without a description shows "No description yet". Descriptions come from Dataverse, so writing them in the solution improves the app and the site together.
- **When a module is ready to show,** add it to [`site/modules.json`](../site/modules.json). That file lists the modules the site shows and holds what the source can't supply: a summary, the table whose icon stands for the module, its library domain and its crosswalk. The build lists how many solutions aren't on the site yet.
- **When adding a doc** to `docs/`, add it to the `DOCS` list in `build.py` with a one-line summary. Crosswalks in `docs/crosswalks/` are picked up on their own.
- **After publishing a release,** the site needs a new deploy so the module's download button and Requires box show it. `release.py publish` starts one, because the push to `main` built the site before the tag existed. If it couldn't, start the workflow from the Actions tab or with `gh workflow run pages.yml --ref main`. Local builds read the release tags from your own git, so run `git fetch --tags` first on another machine. See [Releasing a solution](releasing.md#releasing-a-solution).

The build checks itself and stops with a list of problems when one of these is wrong, so a pull request or push that breaks the site fails its check instead of deploying:

- A link between site pages goes to a page or an anchor that doesn't exist.
- A Markdown link goes to a file in the repository that doesn't exist.
- A doc in `docs/` is missing from the `DOCS` list.
- `site/modules.json` names a module that doesn't exist.
