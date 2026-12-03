# RushDuel.FieldToGraveSpecialSummonOperation

Alias: `RD.FieldToGraveSpecialSummonOperation`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FieldToGraveSpecialSummonOperation(e, tp, eg, ep, ev, re, r, rp, c)
```

## Description

Sends the Group saved by the field selection callback to the GY with REASON_SPSUMMON, then releases the saved Group.


## Source

[`Rush/Utilities/RDSummon.lua:515`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L515)

```lua
function RushDuel.FieldToGraveSpecialSummonOperation(e, tp, eg, ep, ev, re, r, rp, c)
    local g = e:GetLabelObject()
	Duel.SendtoGrave(g, REASON_SPSUMMON)
	g:DeleteGroup()
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddFieldToGraveSpecialSummonProcedure`](/rush/api/functions/RushDuel/AddFieldToGraveSpecialSummonProcedure).

```lua
local op = RushDuel.FieldToGraveSpecialSummonOperation
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L488)
