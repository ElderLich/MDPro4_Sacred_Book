# RushDuel.TripleTributeOperation

Alias: `RD.TripleTributeOperation`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.TripleTributeOperation(e, tp, eg, ep, ev, re, r, rp, c)
```

## Description

Records the procedure's handler as the summoned monster's sole material, then releases that handler with the summon and material reasons.


## Source

[`Rush/Utilities/RDSummon.lua:355`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L355)

```lua
function RushDuel.TripleTributeOperation(e, tp, eg, ep, ev, re, r, rp, c)
    local mg = Group.FromCards(e:GetHandler())
    c:SetMaterial(mg)
    Duel.Release(mg, REASON_SUMMON + REASON_MATERIAL)
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.CreateTripleTribute`](/rush/api/functions/RushDuel/CreateTripleTribute).

```lua
e1:SetOperation(RushDuel.TripleTributeOperation)
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L336)
