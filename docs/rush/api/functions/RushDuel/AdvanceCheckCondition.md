# RushDuel.AdvanceCheckCondition

Alias: `RD.AdvanceCheckCondition`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AdvanceCheckCondition(e, tp, eg, ep, ev, re, r, rp)
```

## Description

Checks that the linked material check recorded a nonzero flag and that the handler was Tribute Summoned.


## Source

[`Rush/Utilities/RDSummon.lua:206`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L206)

```lua
function RushDuel.AdvanceCheckCondition(e, tp, eg, ep, ev, re, r, rp)
    return e:GetLabelObject():GetLabel() ~= 0 and e:GetHandler():IsSummonType(SUMMON_TYPE_ADVANCE)
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.CreateAdvanceCheck`](/rush/api/functions/RushDuel/CreateAdvanceCheck).

```lua
e2:SetCondition(RushDuel.AdvanceCheckCondition)
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L201)
