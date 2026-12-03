# RushDuel.FusionSummonFlagCondition

Alias: `RD.FusionSummonFlagCondition`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FusionSummonFlagCondition(e, tp, eg, ep, ev, re, r, rp)
```

## Description

Returns whether the handler's summon type includes SUMMON_TYPE_FUSION, for the Special Summon success listener.


## Source

[`Rush/Utilities/RDSummon.lua:319`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L319)

```lua
function RushDuel.FusionSummonFlagCondition(e, tp, eg, ep, ev, re, r, rp)
    return e:GetHandler():IsSummonType(SUMMON_TYPE_FUSION)
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.CreateFusionSummonFlag`](/rush/api/functions/RushDuel/CreateFusionSummonFlag).

```lua
e1:SetCondition(RushDuel.FusionSummonFlagCondition)
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L314)
