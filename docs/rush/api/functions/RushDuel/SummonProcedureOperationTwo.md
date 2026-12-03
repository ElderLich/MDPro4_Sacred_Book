# RushDuel.SummonProcedureOperationTwo

Alias: `RD.SummonProcedureOperationTwo`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SummonProcedureOperationTwo(filter, operation)
```

## Description

Builds the callback that selects two Tributes' worth of material, records and releases the selection, then passes the summoned card and the actual material Group to the optional operation.


## Source

[`Rush/Utilities/RDSummon.lua:103`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L103)

```lua
function RushDuel.SummonProcedureOperationTwo(filter, operation)
    return function(e, tp, eg, ep, ev, re, r, rp, c)
        local mg = RushDuel._private_get_tribute_group(filter, e, tp)
        local sg = Duel.SelectTribute(tp, c, 2, 2, mg)
        c:SetMaterial(sg)
        Duel.Release(sg, REASON_SUMMON + REASON_MATERIAL)
        if operation then
            operation(e, tp, eg, ep, ev, re, r, rp, c, sg)
        end
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddSummonProcedureTwo`](/rush/api/functions/RushDuel/AddSummonProcedureTwo).

```lua
e1:SetOperation(RushDuel.SummonProcedureOperationTwo(filter, operation))
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L88)
