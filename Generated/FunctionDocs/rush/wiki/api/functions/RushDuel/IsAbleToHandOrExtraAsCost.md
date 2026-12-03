# RushDuel.IsAbleToHandOrExtraAsCost

Alias: `RD.IsAbleToHandOrExtraAsCost`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsAbleToHandOrExtraAsCost(card)
```

## Description

Accepts a card that can return to the hand as a cost or can return to the Extra Deck as a cost. This covers Extra Deck monsters that cannot stay in the hand.

### Upstream source comment

```text
条件: 可以作为Cost回到手卡或者额外卡组
```


## Source

[`Rush/Utilities/RDCondition.lua:122`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L122)

```lua
function RushDuel.IsAbleToHandOrExtraAsCost(card)
    return card:IsAbleToHandAsCost() or card:IsAbleToExtraAsCost()
end
```
