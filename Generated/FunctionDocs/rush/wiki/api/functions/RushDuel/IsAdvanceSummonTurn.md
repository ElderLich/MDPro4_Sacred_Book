# RushDuel.IsAdvanceSummonTurn

Alias: `RD.IsAdvanceSummonTurn`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsAdvanceSummonTurn(card)
```

## Description

Requires a successful RD.IsSummonTurn check and SUMMON_TYPE_ADVANCE on the monster. Use it for an effect available on the turn of its Tribute Summon.

### Upstream source comment

```text
条件: 这张卡攻击表示上级召唤的回合
```


## Source

[`Rush/Utilities/RDCondition.lua:34`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L34)

```lua
function RushDuel.IsAdvanceSummonTurn(card)
    return RushDuel.IsSummonTurn(card) and card:IsSummonType(SUMMON_TYPE_ADVANCE)
end
```
