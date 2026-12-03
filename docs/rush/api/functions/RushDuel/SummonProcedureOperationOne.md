# RushDuel.SummonProcedureOperationOne

Alias: `RD.SummonProcedureOperationOne`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SummonProcedureOperationOne(filter, operation)
```

## Description

Builds the callback that selects one Tribute's worth of material, records and releases the selection, then calls the optional operation with the summoned card and material Group as the last arguments.


## Source

[`Rush/Utilities/RDSummon.lua:68`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L68)

```lua
function RushDuel.SummonProcedureOperationOne(filter, operation)
    return function(e, tp, eg, ep, ev, re, r, rp, c)
        local mg = RushDuel._private_get_tribute_group(filter, e, tp)
        local sg = Duel.SelectTribute(tp, c, 1, 1, mg)
        c:SetMaterial(sg)
        Duel.Release(sg, REASON_SUMMON + REASON_MATERIAL)
        if operation then
            operation(e, tp, eg, ep, ev, re, r, rp, c, sg)
        end
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddSummonProcedureOne`](/rush/api/functions/RushDuel/AddSummonProcedureOne).

```lua
e1:SetOperation(RushDuel.SummonProcedureOperationOne(filter, operation))
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L52)
