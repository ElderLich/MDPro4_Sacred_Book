# RushDuel.FieldToGraveSpecialSummonCondition

Alias: `RD.FieldToGraveSpecialSummonCondition`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FieldToGraveSpecialSummonCondition(filter, count, location)
```

## Description

Builds a hand summon condition that tests whether exactly count cards matching filter in your chosen location can leave while allowing the summoned monster a Monster Zone.


## Source

[`Rush/Utilities/RDSummon.lua:492`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L492)

```lua
function RushDuel.FieldToGraveSpecialSummonCondition(filter, count, location)
    return function(e, c)
        if c == nil then
            return true
        end
        local tp = c:GetControler()
        local mg = Duel.GetMatchingGroup(filter, tp, location, 0, nil, e, tp)
        return mg:CheckSubGroup(Auxiliary.mzctcheck, count, count, tp)
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddFieldToGraveSpecialSummonProcedure`](/rush/api/functions/RushDuel/AddFieldToGraveSpecialSummonProcedure).

```lua
local con = RushDuel.FieldToGraveSpecialSummonCondition(filter, count, location)
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L486)
