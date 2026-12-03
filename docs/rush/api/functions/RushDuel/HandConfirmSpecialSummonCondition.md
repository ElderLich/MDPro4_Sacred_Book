# RushDuel.HandConfirmSpecialSummonCondition

Alias: `RD.HandConfirmSpecialSummonCondition`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.HandConfirmSpecialSummonCondition(filter)
```

## Description

Builds a condition requiring an open Monster Zone and one hand card accepted by filter(candidate, e, tp, summoningCard). The summoning card is in the candidate pool.


## Source

[`Rush/Utilities/RDSummon.lua:418`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L418)

```lua
function RushDuel.HandConfirmSpecialSummonCondition(filter)
    return function(e, c)
        if c == nil then
            return true
        end
        local tp = c:GetControler()
        return Duel.GetLocationCount(tp, LOCATION_MZONE) > 0 and
                   Duel.IsExistingMatchingCard(filter, tp, LOCATION_HAND, 0, 1, nil, e, tp, c)
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddHandConfirmSpecialSummonProcedure`](/rush/api/functions/RushDuel/AddHandConfirmSpecialSummonProcedure).

```lua
local con = RushDuel.HandConfirmSpecialSummonCondition(filter)
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L412)
