# RushDuel.IsOperatedGroupExists

Alias: `RD.IsOperatedGroupExists`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsOperatedGroupExists([function filter], [int count], [Card|Group|nil expect]) -> bool
```

## Description

Tests the Group from the most recent core operation. Read it immediately after that operation. Pass a location check in filter when the outcome depends on where a card ended up.

## Parameters

- `filter` `function` (optional) — Predicate tested on each operated Card. Omit it to skip the check entirely.
- `count` `int` (optional) — Minimum required matches when a predicate is supplied.
- `expect` `Card|Group|nil` (optional) — Cards excluded from the matches.

## Returns

- `bool`: True if filter is nil, otherwise the result of Group.IsExists.

## Example

```lua
-- Sevens Road Witch (c120115001.lua) checks its Special Summon result first,
-- then checks that the operated Group contains its named monster.
local summoned_named_card=RD.IsOperatedGroupExists(cm.exfilter,1,nil)
```

## Source

[`Rush/Utilities/RDCondition.lua:426`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L426)

```lua
function RushDuel.IsOperatedGroupExists(filter, count, expect)
    return filter == nil or Duel.GetOperatedGroup():IsExists(filter, count, expect)
end
```
