# Function Docs Refresh Report

Generated: 2026-12-03T19:52:15+00:00

## Outputs

- `Generated/FunctionDocs/api_functions.generated.json`
- `Generated/FunctionDocs/_functions.generated.txt`
- `Generated/FunctionDocs/_function_english.generated.txt`
- `Generated/FunctionDocs/constants.generated.json`
- `Generated/FunctionDocs/constant_english.generated.lua`
- `Generated/FunctionDocs/constants.generated.md`
- `Generated/FunctionDocs/constant_translation_backlog.md`
- `Generated/FunctionDocs/function_translation_backlog.md`
- `Generated/FunctionDocs/comparison.generated.json`
- `Generated/FunctionDocs/report.md`
- `Generated/FunctionDocs/wiki/index.md`
- `Generated/FunctionDocs/wiki/api/index.md`
- `Generated/FunctionDocs/wiki/api/functions/index.md`
- `Generated/FunctionDocs/wiki/api/constants.md`
- `Generated/FunctionDocs/wiki/.vitepress/config.mts`

## Function Sources

- Generated functions: 1016
- Core-bound functions: 616
- Lua helper functions: 388
- Stub-only functions: 12
- Native bindings without a declaration in `Define/def.lua`: 8
- Existing DataEditorX `_functions.txt`: 1016
- Existing DataEditorX `_function_english.txt`: 1016
- Added versus DataEditorX `_functions.txt`: 0
- Dropped versus DataEditorX `_functions.txt`: 0

## Namespaces

- `Auxiliary`: 375
- `Card`: 292
- `Debug`: 11
- `Duel`: 229
- `Effect`: 55
- `Global`: 1
- `Group`: 45
- `bit`: 8

## English Coverage

- `source_alias`: 2
- `translated_exact`: 1014

## Core Binding Gaps

These native functions have no declaration in `Define/def.lua`. Their generated pages can still carry reviewed signatures and explanations from Sacred Book.

- `Card.GetPreviousCardTypeOnField`
- `Card.IsPreviousCardTypeOnField`
- `Group.__add`
- `Group.__band`
- `Group.__bor`
- `Group.__bxor`
- `Group.__len`
- `Group.__sub`

Documented stubs that do not appear in this core binding scan:

- `Card.Metallization_material`
- `Card.branded_fusion_check`
- `Card.cyber_fusion_check`
- `Card.destruction_swordsman_fusion_check`
- `Card.hero_fusion_check`
- `Card.mat_filter`
- `Card.mat_group_check`
- `Card.red_eyes_fusion_check`
- `Card.synchro_fusion_check`
- `Card.ultimate_fusion_check`
- `Card.zw_equip_monster`
- `Group.ForEach`

## Return Signature Audit

The audit lists helpers documented as `void` when the helper itself returns a value. Returns inside callbacks belong to those callbacks.

- Count: 0

- None

## Compatibility Findings

- DataEditorX currently consumes `_functions.txt` through `CodeConfig.AddFunction()`, so the generated bullet text keeps that format.
- The VitePress reference uses the generated function and constant data. The site generator adds card-script usage and links to the authored lessons.
- Reviewed function summaries, signatures, parameters, and returns are loaded from `Tools/FunctionDocs/function_doc_overrides.json` instead of being embedded in the generator.
- DataEditorX `MySyntaxHighlighter.cs` receives function names from `CodeConfig.LongTooltipDic`, so highlighting follows the generated `_functions` or `_function_english` file after tooltips are loaded.

## Constant Findings

Effect Creator counts describe the shipped `effect_creator_settings.txt` catalog.

- DataEditorX constants: 867
- Local utility constants: 867
- Missing in DataEditorX: 0
- Changed values: 0
- Removed from local: 0
- Effect creator active `EFFECT_*` names: 295
- Effect creator commented `EFFECT_*` names: 6
- Effect creator effect-code names: 262
- Effect creator property names: 33
- Local `EFFECT_*` constants: 326
- Local effect-code constants: 267
- Local effect-property constants: 40
- `effect_creator_settings.txt` missing effect-code constants: 0
- `effect_creator_settings.txt` missing effect-property constants: 0
- Reserved/internal effect-code constants intentionally ignored: 5
- Internal property constants intentionally ignored: 7
- Unknown active effect creator names: 0
- Generated constant docs: 867

Constant English status:

- `existing_english`: 4
- `from_project_cache`: 789
- `reviewed_english`: 19
- `translated_exact`: 28
- `translated_name`: 27

Examples missing in DataEditorX constants:


Examples changed constant values:


## Category Findings

- DataEditorX English categories: 36
- MDPro4 English category labels: 32
- Category mismatches: 0

## Added Function Examples


## Dropped DataEditorX Function Examples


## Updating the reference and editor

The [paired update workflow](../../AGENTS.md) lists the commands for refreshing source pins, generating the public site, synchronizing all six DataEditorX exports and checking them with `--check`.

Correct Standard function contracts in `Tools/FunctionDocs/function_doc_overrides.json`. Rush contracts and module summaries live in `Tools/FunctionDocs/rush_doc_overrides.json` and `Tools/FunctionDocs/rush_summaries/`. Regenerate the reference again after editor sync so this comparison reflects the promoted data.
