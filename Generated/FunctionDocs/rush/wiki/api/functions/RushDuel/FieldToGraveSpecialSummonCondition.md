# RushDuel.FieldToGraveSpecialSummonCondition

Alias: `RD.FieldToGraveSpecialSummonCondition`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FieldToGraveSpecialSummonCondition(any filter, any count, any location) -> any
```

## Description

Rush Duel helper declared in `RDSummon.lua`. Its argument names are extracted from the pinned source; parameter and return types have not yet been reviewed.

## Parameters

- `filter` `any`: Type and behavior are not yet reviewed; see the source.
- `count` `any`: Type and behavior are not yet reviewed; see the source.
- `location` `any`: Type and behavior are not yet reviewed; see the source.

## Returns

- `any`: Return contract has not been reviewed; inspect the source below.

## Source

`Rush/Utilities/RDSummon.lua:492`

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
