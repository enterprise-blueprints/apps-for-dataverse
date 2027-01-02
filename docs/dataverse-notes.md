# Dataverse notes

[Building and changing modules](building.md) · [Design conventions](design-conventions.md) · [Versions and releases](releasing.md)

What we've learned about how Dataverse and Power Automate behave, mostly from things that went wrong. [Building and changing modules](building.md) has the steps to follow; look here before trying something new, and when something fails.

Each note says what happens, then what to do about it. Add one when Dataverse does something the documentation doesn't say or that cost time to work out. Correct or remove one that turns out to be wrong.

## Calling the Web API

- **Binding a global choice by name fails** with "Guid should contain 32 digits". Bind it by its MetadataId, which `schema.choice()` does.
- **A table's name in a web address is its logical name plus an "s",** unless something else was set when it was created. `appbase_recordssearch` became `appbase_recordssearchs`, not "searches". A flow saved with the wrong name gives no error until it runs. Look the name up with `EntityDefinitions(LogicalName='...')?$select=EntitySetName`.
- **`RemoveSolutionComponent` needs the table's MetadataId,** not the solution component's ID. `schema.remove_shells()` handles this.
- **Removing a table from a solution takes the solution's own columns on it out too.** The columns stay in the environment, but the next sync drops them from the source. `schema.remove_shells()` keeps a table that holds one of the solution's own lookups, forms or views, and `schema.add_lookup_to_solution()` puts one back.
- **Metadata calls time out now and then.** `dv.py` retries them. A retried call sometimes went through the first time, so make scripts safe to rerun. The `schema.py` helpers check before they create.
- **A script that runs longer than an hour outlives its token,** and Dataverse answers 401. `dv.py` gets a new token after 45 minutes, and once more on a 401.
- **A new choice value doesn't show in reads until it's published.** `GlobalOptionSetDefinitions` returns the published values, so a script that adds values with `schema.add_option()` and then orders them with `schema.order_options()` has to order them from the values it added, not from a fresh read.
- **A few messages exist only in the older SOAP service,** such as `ConvertDateAndTimeBehavior`. The `sdkmessages` table lists a message that the Web API's `$metadata` doesn't. `convert_dates.py` shows how to call one, and `pac`'s copy of `Microsoft.Xrm.Sdk.dll` can write a sample request to copy the format from.
- **Reads can be out of date for a minute or so after a schema change or an import.** Some servers still use the old column definitions, so counts disagree and values come back empty. Read again before treating it as lost data.
- **Looking before a save doesn't stop two people from saving the same thing.** With two at the same moment, both got through 99 times of 100. Look after the save to find it, or use a unique key. To refuse the second one, send a `$batch` change set that updates a shared row with `If-Match` and its `@odata.etag`, and creates the record. The loser gets 412 and nothing of theirs is saved. `place_test.py together` shows all three.
- **The Web API has `LocalTimeFromUtcTime`, and not `UtcTimeFromLocalTime`.** The second answers 404 with "Resource not found for the segment", and `$metadata` doesn't list it. In a flow, use `convertToUtc()`.
- **Opening a connection for every call is slow and drops more often.** A script with hundreds of calls should reuse one connection per thread, and must keep a separate one for each environment. A connection reused for a second environment answers from the first one without an error.

## Solutions, syncs and imports

- **Syncing from inside `src` fails** with "file being used by another process", because the shell holds the folder open. A failed sync can leave `src` half empty, and the next sync then fails with a versioning error. Run `git checkout -- src` and sync again from the module folder.
- **A reference that's still in use blocks an import.** For example, a subgrid on another table's form stops the import with "dependent component does not exist" once its table moves elsewhere. Remove the reference first.
- **Changing the schema during an import** makes one of them fail. Wait for the import to finish before running a script that changes tables, or a sync.
- **A new environment refuses `--async` imports at first,** with "Async operations are currently disabled". Import without `--async` until it accepts them.
- **A managed install can't move to a lower version.** A dev environment with Core installed as managed at 1.3.0.0 can't take 1.2.1.1 back. See [Versions and releases](releasing.md#versions).
- **A sync can delete `src` partway.** When a shell's working directory was inside the module's `src`, `pac solution sync` deleted the folder's files, failed, and then couldn't run again because `src/Other/Solution.xml` was gone. Restore the folder with `git checkout -- <module>/src`, then sync again from the module folder; the sync brings back everything in the dev environment, including what wasn't committed yet. Run each sync from a shell outside `src`.
- **A table in one solution shows the columns every other solution adds to it.** To list a solution's own columns, read its source files, not the environment's table definition.
- **Raise Revision in the environment, then sync.** Patch `version` on the solution's row in `solutions` where it's unmanaged. The sync writes it to `Solution.xml`.
- **A sync writes what the environment has, even where it's behind the repository.** Read the whole diff before committing it. A full sync of the domain modules lowered Investigations' version from 3.0.0.0 to 2.1.0.0, brought back a table that had moved to Core, and saved flows as turned on, which would turn them on for everyone who installs. Restore those lines, or make a small change in the source by hand.
- **An import can turn automatic numbers off.** It writes each column as the source has it. When a column was set to number itself in the environment and nobody synced before the next import, the import put the old setting back, with no error. Sync after changing the schema, before editing files. If it has happened, set the numbers again and sync.
- **Moving a table to another solution doesn't take it out of the old one.** Where the old solution is unmanaged, remove the table, its choices and its icon with `RemoveSolutionComponent`, which takes them out without deleting them. First check in `solutioncomponents` that the new solution holds them. Otherwise the next sync brings the table's source back.
- **A sync can drop one of Microsoft's own views,** such as Account's Active Accounts, when nothing in it changed. Restore the file with `git checkout`.

## Tables and choices

- **New choice values continue the module's series,** 147130xxx. Values only need to be unique within one choice, but continuing the series avoids confusion. Check `src/OptionSets` for the highest value in use.
- **A table's name column can number itself.** Read the column's `StringAttributeMetadata`, set `AutoNumberFormat`, and PUT it back. `schema.number_the_name()` does it. Rows keep the names they had, a value that's sent is kept, and the label can change in the same call, though Microsoft's page for makers says it can't.
- **One search can look up and down a list of places.** FetchXML's `eq-or-above` and `eq-or-under` work in a `link-entity` filter, so a booking can be found from the place above or below it. The lookup to the parent needs `IsHierarchical` set to true, as Core's Location has. `place_test.py clash` shows the search.
- **Renaming a table doesn't rename its views.** The system views keep names like "Active Investigation Referrals". Use `forms.rename_views()`.
- **A lookup on one of Microsoft's tables needs a prefix in its relationship's name.** `systemuser_Person` failed with "must start with a valid customization prefix". `schema.lookup()` names it `appbase_systemuser_Person`.

## Dates

- **Store a date-only column as Date Only.** `schema.date()` does. Dataverse's default, User Local, stores midnight in someone's time zone, so a date that a flow or an import writes shows a day early west of UTC. The [date-only columns proposal](proposals/date-only-columns.md) has the full story.
- **The behavior can change once, from User Local, and never back.** Changing it doesn't convert stored values, and neither does installing an upgrade. Unconverted dates look right on screen, but a filter for an exact date misses them. `convert_dates.py` does the whole job.
- **A Date Only column refuses a time.** Write `2027-01-11` through the Web API, not `2027-01-11T00:00:00Z`. `pac data import` accepts either.
- **In the source, `Behavior` is 1 for User Local, 2 for Date Only and 3 for Time Zone Independent.**
- **`utcNow()` in a flow is already tomorrow on a US evening.** A flow that records today's date gets the wrong one after 7 or 8 p.m. Eastern.
- **Check dates as someone in another time zone.** An account set to UTC hides these faults. Set `timezonecode` on the test user's row in `usersettingscollection` to 20 for Central, then put back 92 for UTC.

## Forms and views

- **A form file is packed only when the table's `Entity.xml` has a `<FormXml />` line** before `<RibbonDiffXml />`. A table that came in only for a column doesn't have one. Without it the build and import both succeed, and the next sync deletes the form's files. `<SavedQueries />` does the same job for views.
- **Two columns don't fit every form.** `forms.section()` makes two columns unless told otherwise, and Dataverse rejects that on quick create and card forms. Pass `columns=1` there.
- **Every form has two files,** `<id>.xml` and `<id>_managed.xml`. Change both; the `forms.py` helpers do.
- **A form rewritten under a new ID adds a second form** instead of replacing the first. `forms.quick_create()` keeps the existing ID, and `forms.main_form()` keeps the file.
- **A view made through the Web API needs the table's type code in its layout.** A `savedqueries` record's `layoutxml` must have `<grid name="resultset" object="<ObjectTypeCode>" ...>`, or Dataverse answers "The required attribute 'object' is missing."
- **A list on a form can show empty columns without an error.** It shows the columns in the view's `layoutxml` but gets only the ones in its `fetchxml`, so the two must match. In an associated view, the layout's row is named after the table instead of `result`, and a script that looked for `result` once changed only the fetch in 92 views. `forms.set_view_columns()` sets both, and stops if it can't find the row.
- **`disabled` on a grid doesn't make it read-only.** An access team's list on a form kept its New User and Add user buttons with `disabled="true"` on the control.
- **New on a form's list opens the quick create form only when the table is in the app.** Otherwise it opens the full form, with no error. Add the table to `AppModule.xml`; it doesn't need a place in the site map.
- **Search looks only where the Quick Find view says,** which is only the name on a new table. `forms.set_find_columns()` adds more. A lookup in it matches on the name the lookup shows.
- **Search matches from the start of the text,** so "Cox" doesn't find Kenneth Cox. `*Cox` does.
- **A Quick Find view's query can't be changed through the Web API.** Patching its `fetchxml` fails with "An unexpected error occurred.", even with the same text. Change it in the source and import the solution.

## Rules that run inside a save

- **A real-time workflow can refuse a save, and a cloud flow can't.** Its Stop Workflow step with the status Canceled gives a 400 with our message, and nothing is saved. That applies to administrators too. Set to run as its owner, it reads related records that the person saving can't open.
- **A script can create one.** Post to `workflows` with `category` 0, `type` 1, `mode` 1, `scope` 4 and the XAML, then set `statecode` 1 and `statuscode` 2. `rules.rule()` does it. To change one, turn it off, update it and turn it on, so it keeps its ID. A new one would leave the old one behind in an environment that gets an upgrade.
- **It sees only the record and the records that its lookups point to.** It can't look at child rows, so put the rule on the child, or stop the parent's column from changing. One rule can read several lookups' records, and compare a choice with fixed values.
- **It runs when a file column changes,** if the column is in its list of columns. That can lock a file. A file column holds an ID, which changes with every upload, even of the same file.
- **It can build a name from several columns,** and from a record that a lookup points to. `rules.join()` writes the steps. A whole number over 999 comes out with a comma, a choice comes out as its words, and an empty column leaves a gap. `rules.name_from()` leaves out the parts that are empty. It writes one rule with a block for every mix of them.
- **A date and time in a name comes out in the time zone of the rule's owner,** with the time, such as `6/3/2026 4:30 PM` for a hearing that starts at 9:30 in California. Leave it out of names, and show the column in the lookup view. A date-only column is safe.
- **Saving a column with the value it already has still starts it.** So a flow can make a rule run again on child rows, which the parent's rule can't reach.
- **Importing a solution rewrites every rule, and can lose its text.** Plain text is cut at a comma, so `, ` became `"`. A message written straight into `TerminateWorkflow`'s `Reason` comes out empty. The rule still turns on and nothing fails. `rules.py` writes commas, apostrophes and other marks as character codes and lays the message out as Dataverse does, and both came through. Test a rule after an import, not only where it was made.
- **It isn't in a solution until it's added,** as component type 29. An export without it gives no warning.
- **A FetchXML filter can compare columns in two tables** with `valueof="alias.column"`. It refuses a text column against a file column: "are not supported for comparison".

## Cloud flows

- **Records as action inputs are objects.** A bound or unbound action's record input, such as AddUserToRecordTeam's Record and TeamTemplate, takes an object like the Web API's, with the type and the ID: `{"@@odata.type": "Microsoft.Dynamics.CRM.teamtemplate", "teamtemplateid": "<id>"}`. A string like `teamtemplates(<id>)` fails with "not convertible to type/format 'Object'". Write the key `@@odata.type`, because a flow reads anything starting with `@` as an expression.
- **Double an apostrophe in a step's name** when an expression refers to it: `outputs('List_the_employee''s_assignments')`. A single one saves without a complaint, then the flow won't turn on ("Unable to parse template language expression").
- **A trigger doesn't carry the display names of lookups or choices.** `triggerOutputs()?['body/_appbase_employee_value@OData.Community.Display.V1.FormattedValue']` is empty, and nothing fails. Look the record up with a Get a row step and use its name.
- **Send null, not an empty string, to leave a lookup blank.** Write `@if(empty(...), null, concat(...))`, not `@{if(...)}`, which turns null into an empty string. Creating a record ignores the empty string, but updating one fails with "The supplied reference link -- -- is invalid".
- **`@null` in an update clears a date, a text column or a lookup.** For a lookup, send it to the `@odata.bind` item.
- **An "added or changed" trigger says which one it was** in `triggerOutputs()?['body/SdkMessage']`: `Create` or `Update`.
- **`addToTime()` with Month or Year stops at the end of a short month.** August 31 plus 6 months is February 28.
- **A flow that checks for a record before creating it needs to run one at a time.** Two quick changes start two runs, and both find nothing. Set the trigger's `runtimeConfiguration` to `{"concurrency": {"runs": 1, "maximumWaitingRuns": 100}}`.
- **A trigger carries the record as it was when it changed,** not as it is when the run starts. A run that waited its turn still sees an empty lookup that an earlier run has since filled. Read the record again with a Get a row step before deciding what to create.
- **`createArray()` with no arguments saves, then fails when it runs** with "expects a comma separated list of parameters". Use `json('[]')` for an empty list.
- **An activity's owner has its own name in a flow.** For Core's Action Item it's `item/ownerid_appbase_actionitem@odata.bind`. With `item/ownerid@odata.bind`, saving fails with "The API operation does not contain a definition for parameter".
- **A flow that works on many records at once doesn't keep their order.** Sixty sign-ups saved together were answered by steps that overlapped, and some later ones won. When order matters, run one at a time and have each run answer the oldest record still waiting, not the one that started it. `spot_flow_test.py` has both, and a script stood in for the flow.
- **A flow can be saved with no connection,** as long as it's off. Its connection reference can be empty until someone signs in to make the connection.
- **A scheduled flow can be run at any time for a test.** Post to its trigger's `run` address on `api.flow.microsoft.com`, with the same Azure CLI token as in the note on failed runs below. An hour in the schedule is UTC unless the trigger names a time zone. Give minutes too.
- **After changing a column's type or behavior, turn the flows that write to it off and on again.** The Dataverse connector remembers the old type, so a flow that's on keeps sending values the old way and fails, such as a time in a Date Only column ("Cannot convert the literal ... to the expected type 'Edm.Date'").
- **A flow's runs are in the `flowruns` table,** with each run's status and any error, so a script can check a run without opening the portal. A run can take five minutes or so to show up there, so an empty result just after a test doesn't mean nothing failed.
- **A failed run's real error is inside the failed step.** `flowruns` often says only "An action failed". Get the run from `api.flow.microsoft.com` with `$expand=properties/actions` and an Azure CLI token for `https://service.flow.microsoft.com/`, then open the step's `outputsLink` for Dataverse's message.

## Roles and access teams

- **`IsSecured` is ignored when a lookup is created with its relationship.** The call succeeds and the column is open to everyone. Secure it afterwards, and read `IsSecured` back. `schema.lookup(..., secure=True)` does both.
- **A new table, column or newly secured column takes a while to reach every server.** Until then a call can give 404, a 400 saying the attribute "was not found in the MetadataCache", or a field security profile that refuses the column as "NOT secured". One good answer isn't enough, because the next call can reach another server. `schema.table()` waits for five in a row, and `schema.secure_column()` and `schema.security_profile()` retry.
- **A secured lookup gives no error to someone without the profile.** They read a blank, a filter on it finds nothing, and a list built on it is empty. Setting it does fail, with 403. A flow whose account lacks the profile can therefore miss a record that exists and make a second one. System administrators read every secured column, so test with an ordinary user: `TestUser.set_profiles()` in `test_user.py`.
- **Access team templates are solution components.** They land in `src/Other/Customizations.xml`, and a form's access team grid refers to the template by ID. Removing a record's last team member deletes that record's team. That team works for its one record and what cascades from it: [Microsoft says](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/use-access-teams-owner-teams-collaborate-share-information) it can't be shared with other records, while a team you create can. Trying it gives "You can't share or unshare a record with a system-generated access team". A team you create also stays when its last member leaves.
- **Only one relationship to a table can cascade.** Once one cascades Share, Assign or Reparent, no other can. When two modules share a table, their cases can't both cascade to it. One shared parent, business units, team ownership, or a flow that shares records are the other ways to give access. The limit comes from [Microsoft's documentation](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/create-edit-entity-relationships), and we haven't tried it.
- **An import accepts a second cascading relationship, and the table then breaks.** Setting one directly fails with "Cannot create another parental relation". Importing an unmanaged solution that holds one succeeds, and afterwards a record that fills in both lookups fails with "An entity can have only one parent entity". Records that fill in one still work. Set one relationship back to stop cascading.
- **A new owner can't open the records already under a case.** When the relationship cascades Share but not Assign, an owner gets access to a child when it's created, and the next owner doesn't inherit it. They see only children added after they took over. Assign set to `UserOwned` moves only the last owner's children, closed ones too. Adding the new owner to the case's access team opens everything, before or after the change of owner. `access_test.py` shows each case.
- **Cascaded access doesn't show in the Share dialog.** Dataverse records it as inherited access, which neither the dialog nor `RetrieveSharedPrincipalsAndAccess` lists. Query `principalobjectaccessset` for the record and look at `inheritedaccessrightsmask` to see it.
- **`AddPrivilegesRole` never removes a privilege.** `schema.set_privileges()` uses it, so rerunning it with fewer rights leaves the old ones. Take a privilege away in the role editor or with `RemovePrivilegeRole`.
- **Setting a lookup needs Append To on the record it points to,** at a depth that reaches that record, as well as Append on the record being changed. A role with full rights to a table still gets 403 when a required lookup names someone else's record. Test creating a record with every required lookup filled in.
- **A lookup shows the name of a record to people who can't open it.** Reading the record itself gives 403, and `$expand` returns nothing, but the lookup's `FormattedValue` still carries the name. Only column security on the lookup hides it. This matters wherever a shared table points at a sensitive case, and even a harmless name shows that the case exists.
- **A formula column shows values from records the reader can't open,** and from secured columns. Dataverse works it out with a system account. `legal_test.py names` and `legal_test.py payment` show both. [Microsoft says so](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/define-calculated-fields) for calculated columns. Joining tables in a query doesn't have this problem: the joined values come back empty.
- **A table's name column can't be secured,** and neither can an activity's Regarding. `CanBeSecuredForRead` and the two like it are false. Anyone who can change a record can type a private name there, and every lookup then shows it.
- **A secured column with an automatic number stops people from creating rows,** with "does not have create permissions to a ... secured field", even when they send no value. Give them a field security profile that allows Create and Read, and not Update.
- **An access-restricted child needs a relationship that doesn't cascade.** The owner of the parent can open a child under a cascading one, whoever owns the child.
- **A team with no role can't own a record.** The error says the "Principal team" with `privilegeCount=0` "is missing" a read privilege. Give the team a role from its own business unit first.
- **An administrator can act as a test user** with the `CallerObjectId` header, set to the user's `azureactivedirectoryobjectid`. The answers match signing in as that user, so a second test user needs no secret.
- **A record moves to its new owner's business unit** unless `AlwaysMoveRecordToOwnerBusinessUnit` is false and `EnableOwnershipAcrossBusinessUnits` is true. Both are in the organization's `orgdborgsettings`, and a missing one means the default. With the second one on, a user can hold a role from another business unit.
- **An access team template is component type 511,** not 92. A template created with the solution header is already in the solution.
- **An activity table has no privileges of its own,** so `set_privileges()` fails with "No such privileges" for one such as Core's Action Item. Activities use the shared Activity privileges.
- **Emails, calls, meetings, tasks and notes go to a record's new owner.** On a table with activities and notes turned on, they follow an assignment, and the last owner loses them unless a role reaches further. Dataverse is set to pass on a share the same way. `partner_test.py handover` shows the first part.
- **The basic role reads only a person's own notes.** Everyone else sees an empty timeline, with no error. Give a module's role Read on Note at the depth it has for Activity. `set_privileges()` takes `Note` and `Activity` as table names.
- **Sharing a record only reaches tables a role already covers.** A user on a case's access team sees the records under it only if one of their roles has at least User-depth Read on those tables. A module whose records judges or other staff read through the case team needs a role that gives them those privileges.
- **A user joins an access team only with every right the template gives.** `AddUserToRecordTeam` fails with "The user can't be added to the team because the user doesn't have the \"prvWrite...\" privilege" when none of the user's roles holds one of the template's rights on the table, at User depth or more. A role whose holders join a case's team needs Write on cases even when they only read the case. In `check_roles.py`, add the test user to a team after giving it the roles being checked, so the join is tested too.

## Sample data

- **The import can lose a record and still say "Data import is complete"** when the connection drops. Look for "Completed Importing 5 of 6" in its output, and run it again. It updates records by ID, so running it twice is safe.
- **A lookup to a user in sample data doesn't load** in another environment, because the user doesn't exist there. The import drops it without an error, so leave those lookups out.
- **The data import fills some lookups in a second pass,** when the target record comes later in the file. Its log shows "queued for second pass updates", and that's normal.
- **An organization-owned table's sample records have no owner.** `pac data import` fails its schema check for a table such as Case Type when the records carry owner fields. Call `SampleData.organization_owned()` on it after adding records.
