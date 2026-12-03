# RushDuel.SummonProcedureConditionZero

Alias: `RD.SummonProcedureConditionZero`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SummonProcedureConditionZero(condition)
```

## Description

Builds a condition requiring a Level 5 or higher monster, a minimum Tribute requirement of zero, an open Monster Zone and any supplied condition(c, e, tp).


## Source

[`Rush/Utilities/RDSummon.lua:33`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L33)

```lua
function RushDuel.SummonProcedureConditionZero(condition)
    return function(e, c, minc)
        if c == nil then
            return true
        end
        local tp = c:GetControler()
        return minc == 0 and c:IsLevelAbove(5) and Duel.GetLocationCount(tp, LOCATION_MZONE) > 0 and
                   (not condition or condition(c, e, tp))
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddSummonProcedureZero`](/rush/api/functions/RushDuel/AddSummonProcedureZero).

```lua
e1:SetCondition(RushDuel.SummonProcedureConditionZero(condition))
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L25)
