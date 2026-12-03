# RushDuel.MaximumSummonFilter

Alias: `RD.MaximumSummonFilter`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.MaximumSummonFilter(c, e, tp, left_code, right_code)
```

## Description

Accepts a card whose code matches either required side piece of the Maximum monster.

### Upstream source comment

```text
极大召唤手续
```


## Source

[`Rush/Utilities/RDMaximum.lua:86`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDMaximum.lua#L86)

```lua
function RushDuel.MaximumSummonFilter(c, e, tp, left_code, right_code)
    return c:IsCode(left_code, right_code)
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.MaximumSummonCondition`](/rush/api/functions/RushDuel/MaximumSummonCondition).

```lua
local mg = Duel.GetMatchingGroup(RushDuel.MaximumSummonFilter, tp, LOCATION_HAND, 0, nil, e, tp, left_code, right_code)
```

[Read the call in RDMaximum.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDMaximum.lua#L98)

Also used by [`RushDuel.MaximumSummonTarget`](/rush/api/functions/RushDuel/MaximumSummonTarget).
