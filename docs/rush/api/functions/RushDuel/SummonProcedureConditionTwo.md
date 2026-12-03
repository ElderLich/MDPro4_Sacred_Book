# RushDuel.SummonProcedureConditionTwo

Alias: `RD.SummonProcedureConditionTwo`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SummonProcedureConditionTwo(filter, condition)
```

## Description

Builds a condition requiring a minimum Tribute requirement of at most two, a legal two-Tribute choice under the optional filter and any supplied condition(c, e, tp).


## Source

[`Rush/Utilities/RDSummon.lua:93`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L93)

```lua
function RushDuel.SummonProcedureConditionTwo(filter, condition)
    return function(e, c, minc)
        if c == nil then
            return true
        end
        local tp = c:GetControler()
        local mg = RushDuel._private_get_tribute_group(filter, e, tp)
        return minc <= 2 and Duel.CheckTribute(c, 2, 2, mg) and (not condition or condition(c, e, tp))
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddSummonProcedureTwo`](/rush/api/functions/RushDuel/AddSummonProcedureTwo).

```lua
e1:SetCondition(RushDuel.SummonProcedureConditionTwo(filter, condition))
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L87)
