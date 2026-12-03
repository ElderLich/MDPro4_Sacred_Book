# RushDuel.HandToGraveSpecialSummonCondition

Alias: `RD.HandToGraveSpecialSummonCondition`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.HandToGraveSpecialSummonCondition(filter, count)
```

## Description

Builds a condition requiring an open Monster Zone and at least count other cards in the player's hand accepted by filter(candidate, e, tp).


## Source

[`Rush/Utilities/RDSummon.lua:455`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L455)

```lua
function RushDuel.HandToGraveSpecialSummonCondition(filter, count)
    return function(e, c)
        if c == nil then
            return true
        end
        local tp = c:GetControler()
        return Duel.GetLocationCount(tp, LOCATION_MZONE) > 0 and
                   Duel.IsExistingMatchingCard(filter, tp, LOCATION_HAND, 0, count, c, e, tp)
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddHandToGraveSpecialSummonProcedure`](/rush/api/functions/RushDuel/AddHandToGraveSpecialSummonProcedure).

```lua
local con = RushDuel.HandToGraveSpecialSummonCondition(filter, count)
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L449)
