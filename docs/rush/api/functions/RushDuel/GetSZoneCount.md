# RushDuel.GetSZoneCount

Alias: `RD.GetSZoneCount`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GetSZoneCount(int player, int max) -> int
```

## Description

Returns the available Spell &amp; Trap Zone count capped by max.

## Parameters

- `player` `int` — Player, 0 or 1.
- `max` `int` — Upper bound; required by math.min.

## Returns

- `int`: Capped available zone count.

## Source

[`Rush/Utilities/RDFunction.lua:133`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L133)

```lua
function RushDuel.GetSZoneCount(player, max)
    local ct = Duel.GetLocationCount(player, LOCATION_SZONE)
    return math.min(ct, max)
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.SelectAndSet`](/rush/api/functions/RushDuel/SelectAndSet).

```lua
local ct = RushDuel.GetSZoneCount(tp, max)
```

[Read the call in RDAction.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L189)

Also used by [`RushDuel.CanSelectAndSet`](/rush/api/functions/RushDuel/CanSelectAndSet), [`RushDuel.SelectGroupAndSet`](/rush/api/functions/RushDuel/SelectGroupAndSet), [`RushDuel.CanSelectGroupAndSet`](/rush/api/functions/RushDuel/CanSelectGroupAndSet).
