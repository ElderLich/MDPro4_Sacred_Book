# RushDuel.SummonProcedureConditionThree

Alias: `RD.SummonProcedureConditionThree`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SummonProcedureConditionThree(filter, condition)
```

## Description

Builds a condition requiring a minimum Tribute requirement of at most three, a legal three-Tribute choice under the optional filter and any supplied condition(c, e, tp).


## Source

[`Rush/Utilities/RDSummon.lua:132`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L132)

```lua
function RushDuel.SummonProcedureConditionThree(filter, condition)
    return function(e, c, minc)
        if c == nil then
            return true
        end
        local tp = c:GetControler()
        local mg = RushDuel._private_get_tribute_group(filter, e, tp)
        return minc <= 3 and Duel.CheckTribute(c, 3, 3, mg) and (not condition or condition(c, e, tp))
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddSummonProcedureThree`](/rush/api/functions/RushDuel/AddSummonProcedureThree).

```lua
e1:SetCondition(RushDuel.SummonProcedureConditionThree(filter, condition))
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L122)
