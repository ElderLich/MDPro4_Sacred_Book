# RushDuel.FilterToHandConfirm

Alias: `RD.FilterToHandConfirm`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FilterToHandConfirm(card, player)
```

## Description

Returns true for a card now controlled by player that previously occupied the Deck, GY, or banishment. The hand-moving helper uses this to decide which cards to reveal to the opponent.

### Upstream source comment

```text
过滤需要给对方确认的卡
```


## Source

[`Rush/Utilities/RDAction.lua:273`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L273)

```lua
function RushDuel.FilterToHandConfirm(card, player)
    return card:IsControler(player) and card:IsPreviousLocation(LOCATION_DECK + LOCATION_GRAVE + LOCATION_REMOVED)
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.SendToHandAndExists`](/rush/api/functions/RushDuel/SendToHandAndExists).

```lua
local cg = g:Filter(RushDuel.FilterToHandConfirm, nil, player)
```

[Read the call in RDAction.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L291)
