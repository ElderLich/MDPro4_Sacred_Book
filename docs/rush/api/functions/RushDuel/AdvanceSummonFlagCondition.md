# RushDuel.AdvanceSummonFlagCondition

Alias: `RD.AdvanceSummonFlagCondition`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AdvanceSummonFlagCondition(e, tp, eg, ep, ev, re, r, rp)
```

## Description

Returns whether the handler's summon type includes SUMMON_TYPE_ADVANCE, for the Normal Summon success listener.


## Source

[`Rush/Utilities/RDSummon.lua:300`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L300)

```lua
function RushDuel.AdvanceSummonFlagCondition(e, tp, eg, ep, ev, re, r, rp)
    return e:GetHandler():IsSummonType(SUMMON_TYPE_ADVANCE)
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.CreateAdvanceSummonFlag`](/rush/api/functions/RushDuel/CreateAdvanceSummonFlag).

```lua
e1:SetCondition(RushDuel.AdvanceSummonFlagCondition)
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L295)
