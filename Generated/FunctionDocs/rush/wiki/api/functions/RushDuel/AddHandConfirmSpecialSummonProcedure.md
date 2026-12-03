# RushDuel.AddHandConfirmSpecialSummonProcedure

Alias: `RD.AddHandConfirmSpecialSummonProcedure`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AddHandConfirmSpecialSummonProcedure(card, desc, filter, value, position)
```

## Description

Registers and returns a Special Summon procedure from the hand that reveals one matching hand card to the opponent, then shuffles the hand. The filter can exclude the monster being summoned.

### Upstream source comment

```text
添加手卡特殊召唤手续: 把手卡1张卡给对方观看
```


## Source

[`Rush/Utilities/RDSummon.lua:411`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L411)

```lua
function RushDuel.AddHandConfirmSpecialSummonProcedure(card, desc, filter, value, position)
    local con = RushDuel.HandConfirmSpecialSummonCondition(filter)
    local tg = RushDuel.HandConfirmSpecialSummonTarget(filter)
    local op = RushDuel.HandConfirmSpecialSummonOperation
    local e1 = RD.AddHandSpecialSummonProcedure(card, desc, con, tg, op, value, position)
    return e1
end
```
