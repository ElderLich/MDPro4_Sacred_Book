# RushDuel.AddFieldToGraveSpecialSummonProcedure

Alias: `RD.AddFieldToGraveSpecialSummonProcedure`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AddFieldToGraveSpecialSummonProcedure(any card, any desc, any filter, any location, any count, any value, any position) -> any
```

## Description

Rush Duel helper declared in `RDSummon.lua`. Its argument names are extracted from the pinned source; parameter and return types have not yet been reviewed.

### Upstream source comment

```text
添加手卡特殊召唤手续: 把场上的卡送去墓地
```

## Parameters

- `card` `any`: Type and behavior are not yet reviewed; see the source.
- `desc` `any`: Type and behavior are not yet reviewed; see the source.
- `filter` `any`: Type and behavior are not yet reviewed; see the source.
- `location` `any`: Type and behavior are not yet reviewed; see the source.
- `count` `any`: Type and behavior are not yet reviewed; see the source.
- `value` `any`: Type and behavior are not yet reviewed; see the source.
- `position` `any`: Type and behavior are not yet reviewed; see the source.

## Returns

- `any`: Return contract has not been reviewed; inspect the source below.

## Source

`Rush/Utilities/RDSummon.lua:485`

```lua
function RushDuel.AddFieldToGraveSpecialSummonProcedure(card, desc, filter, location, count, value, position)
    local con = RushDuel.FieldToGraveSpecialSummonCondition(filter, count, location)
    local tg = RushDuel.FieldToGraveSpecialSummonTarget(filter, count, location)
    local op = RushDuel.FieldToGraveSpecialSummonOperation
    local e1 = RD.AddHandSpecialSummonProcedure(card, desc, con, tg, op, value, position)
    return e1
end
```
