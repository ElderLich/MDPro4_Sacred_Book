# RushDuel.TargetDiscardDeck

Alias: `RD.TargetDiscardDeck`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.TargetDiscardDeck(player, count)
```

## Description

Stores the player and number of cards to send from the Deck, and declares CATEGORY_DECKDES. RD.DiscardDeck() performs the movement during resolution.

### Upstream source comment

```text
对玩家效果: 盲堆 - 对象
```


## Source

[`Rush/Utilities/RDTarget.lua:23`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDTarget.lua#L23)

```lua
function RushDuel.TargetDiscardDeck(player, count)
    Duel.SetTargetPlayer(player)
    Duel.SetTargetParam(count)
    Duel.SetOperationInfo(0, CATEGORY_DECKDES, nil, 0, player, count)
end
```
