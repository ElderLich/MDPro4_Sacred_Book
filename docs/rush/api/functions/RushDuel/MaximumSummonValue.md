# RushDuel.MaximumSummonValue

Alias: `RD.MaximumSummonValue`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.MaximumSummonValue(e, c)
```

## Description

Returns SUMMON_TYPE_MAXIMUM and the zone mask 0x4, placing the center piece in the middle Monster Zone.


## Source

[`Rush/Utilities/RDMaximum.lua:135`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDMaximum.lua#L135)

```lua
function RushDuel.MaximumSummonValue(e, c)
    return SUMMON_TYPE_MAXIMUM, 0x4
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddMaximumProcedure`](/rush/api/functions/RushDuel/AddMaximumProcedure).

```lua
RushDuel.MaximumSummonOperation(left_code, right_code), RushDuel.MaximumSummonValue, POS_FACEUP_ATTACK)
```

[Read the call in RDMaximum.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDMaximum.lua#L48)
