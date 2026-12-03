# RushDuel.IsAbleToHandOrSpecialSummon

Alias: `RD.IsAbleToHandOrSpecialSummon`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsAbleToHandOrSpecialSummon(card, effect, player, position)
```

## Description

Accepts a card that can enter the hand, or one the given player can Special Summon with effect in position while a Monster Zone is free.

### Upstream source comment

```text
条件: 可否加入手卡或特殊召唤
```


## Source

[`Rush/Utilities/RDCondition.lua:130`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L130)

```lua
function RushDuel.IsAbleToHandOrSpecialSummon(card, effect, player, position)
    return card:IsAbleToHand() or (Duel.GetLocationCount(player, LOCATION_MZONE) > 0 and RushDuel.IsCanBeSpecialSummoned(card, effect, player, position))
end
```
