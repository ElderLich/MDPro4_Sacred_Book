# RushDuel.HandToGraveSpecialSummonOperation

Alias: `RD.HandToGraveSpecialSummonOperation`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.HandToGraveSpecialSummonOperation(e, tp, eg, ep, ev, re, r, rp, c)
```

## Description

Sends the saved hand cards to the GY with REASON_SPSUMMON and releases the retained Group.


## Source

[`Rush/Utilities/RDSummon.lua:478`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L478)

```lua
function RushDuel.HandToGraveSpecialSummonOperation(e, tp, eg, ep, ev, re, r, rp, c)
    local g = e:GetLabelObject()
	Duel.SendtoGrave(g, REASON_SPSUMMON)
	g:DeleteGroup()
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddHandToGraveSpecialSummonProcedure`](/rush/api/functions/RushDuel/AddHandToGraveSpecialSummonProcedure).

```lua
local op = RushDuel.HandToGraveSpecialSummonOperation
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L451)
