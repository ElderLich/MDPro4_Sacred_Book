# RushDuel.DiscardDeck

Alias: `RD.DiscardDeck`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.DiscardDeck(player, count)
```

## Description

Sends cards from the top of the selected player's Deck to the GY with REASON_EFFECT and returns the number moved. Omitted player and count use the chain link's target player and parameter.

### Upstream source comment

```text
对玩家效果: 盲堆 - 结算
```


## Source

[`Rush/Utilities/RDTarget.lua:49`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDTarget.lua#L49)

```lua
function RushDuel.DiscardDeck(player, count)
    local p, d = Duel.GetChainInfo(0, CHAININFO_TARGET_PLAYER, CHAININFO_TARGET_PARAM)
    return Duel.DiscardDeck(player or p, count or d, REASON_EFFECT)
end
```
