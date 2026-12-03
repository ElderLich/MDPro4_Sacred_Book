# RushDuel.AddFieldToGraveSpecialSummonProcedure

Alias: `RD.AddFieldToGraveSpecialSummonProcedure`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AddFieldToGraveSpecialSummonProcedure(card, desc, filter, location, count, value, position)
```

## Description

Registers and returns a Special Summon procedure from the hand that sends exactly count matching cards from your specified location to the GY. The selection must leave room for the incoming monster.

### Upstream source comment

```text
添加手卡特殊召唤手续: 把场上的卡送去墓地
```


## Source

[`Rush/Utilities/RDSummon.lua:485`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L485)

```lua
function RushDuel.AddFieldToGraveSpecialSummonProcedure(card, desc, filter, location, count, value, position)
    local con = RushDuel.FieldToGraveSpecialSummonCondition(filter, count, location)
    local tg = RushDuel.FieldToGraveSpecialSummonTarget(filter, count, location)
    local op = RushDuel.FieldToGraveSpecialSummonOperation
    local e1 = RD.AddHandSpecialSummonProcedure(card, desc, con, tg, op, value, position)
    return e1
end
```
