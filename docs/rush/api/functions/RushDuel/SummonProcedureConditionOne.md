# RushDuel.SummonProcedureConditionOne

Alias: `RD.SummonProcedureConditionOne`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SummonProcedureConditionOne(filter, condition)
```

## Description

Builds a condition requiring a Level 7 or higher monster, a minimum Tribute requirement of at most one, a legal one-Tribute choice and any supplied condition(c, e, tp).


## Source

[`Rush/Utilities/RDSummon.lua:57`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L57)

```lua
function RushDuel.SummonProcedureConditionOne(filter, condition)
    return function(e, c, minc)
        if c == nil then
            return true
        end
        local tp = c:GetControler()
        local mg = RushDuel._private_get_tribute_group(filter, e, tp)
        return c:IsLevelAbove(7) and minc <= 1 and Duel.CheckTribute(c, 1, 1, mg) and
                   (not condition or condition(c, e, tp))
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddSummonProcedureOne`](/rush/api/functions/RushDuel/AddSummonProcedureOne).

```lua
e1:SetCondition(RushDuel.SummonProcedureConditionOne(filter, condition))
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L51)
