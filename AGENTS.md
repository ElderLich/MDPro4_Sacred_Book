# Updating Sacred Book and DataEditorX

When the maintainer says **Update** in these linked workspaces, carry out the
paired source refresh below. Use the local upstream checkouts alongside Sacred
Book. The dated snapshot in [UPSTREAM_SOURCES.md](UPSTREAM_SOURCES.md) records
the starting revisions. A request for a specific source or revision takes
precedence.

## Find what changed

1. Check both worktrees. Compare the recorded pins with the current commits in
   `ygopro-scripts`, `ygopro-scripts-define`, `ygopro-core`,
   `ygopro-rush-duel` and `MDPro4_Data`. Inspect the commit history and changed
   paths across each range. Check whether the source inputs have local edits
   before attributing their contents to a commit.
   If the pins, inputs, public notes and editor sync are already current,
   verify them and report the existing snapshot.
2. Read changes to `constant.lua`, `utility.lua`, `procedure.lua`, `def.lua`,
   native rules and bindings, and the Rush `RD*.lua` modules. Follow changed
   helpers to real card scripts. Check the existing lessons and reviewed
   function/constant descriptions for claims or parameter orders affected by
   the update.

## Refresh the snapshots

Run these commands from Sacred Book in PowerShell. Use the equivalent paths if
the sibling checkouts live elsewhere.

```powershell
$locales = '..\MDPro4_Data\Data\locales'
$editorData = '..\DataEditorX\DataEditorX\data'
python Tools/FunctionDocs/refresh_sources.py
python Tools/FunctionDocs/refresh_sources.py --check
Copy-Item -LiteralPath "$locales\en-US\cards.cdb", "$locales\en-US\rush_cards.cdb" -Destination .
Copy-Item -LiteralPath "$locales\en-US\strings.conf" -Destination "$editorData\lua\strings.conf"
python Tools/Site/generate_card_catalog.py --locales-dir $locales
```

The script refresh reads full Git blobs, including files that changed and later
reverted. If it reports extra files, compare them against upstream deletions and
local work. Verify the two root database hashes against their English sources
and check SQLite integrity and card counts for each locale and format.

## Regenerate and sync

Update the reviewed descriptions in `Tools/FunctionDocs/` and any affected
lessons before generating. For a new Rush helper, add its behavior to the
matching file in `rush_summaries/`, or add a verified signature and example
to `rush_doc_overrides.json`. Check where the helper is called, including
inside other Rush modules. For public effect codes, compare the editor’s
shipped `effect_creator_settings.txt` with the constant reference.

```powershell
python Tools/FunctionDocs/generate_function_docs.py
python Tools/DataEditorX/sync_editor_data.py --destination $editorData
python Tools/FunctionDocs/generate_function_docs.py
python Tools/Site/generate_site.py
python Tools/DataEditorX/sync_editor_data.py --destination $editorData --check
```

The second reference pass refreshes the comparison report against the promoted
editor data. The final check verifies that the six exports still match.
Keep the checked-in `featured-card-ids.json` for each format when regenerating
the site. The generator uses those IDs to retain previously published example
URLs as long as their scripts are in the snapshot.

Record the new pins, hashes, row and script counts in
[UPSTREAM_SOURCES.md](UPSTREAM_SOURCES.md). For changes that affect card
authors, add a dated entry to the [public changelog](docs/changelog.md) with
the affected file, a short example from a real card, why the card uses it and
how the relevant arguments or callbacks affect play. On a
repeat update with identical inputs and outputs, keep the existing entry.

## Verify both projects

```powershell
npm run reference:test
npm run site:test
npm run links:check
$env:NODE_OPTIONS = '--max-old-space-size=6144'
npm run site:build
dotnet run --project ../DataEditorX/tests/DataEditorX.RegressionTests.csproj
```

Review the changed paths in both worktrees. Make a separate local commit for
each distinct change, with a descriptive title and a body explaining what
changed and why. Keep a generator change and its corresponding output together.
Report the source revisions, counts, checks and commits. If an upstream checkout
is unavailable, name the missing input and the snapshot that remains in use.
