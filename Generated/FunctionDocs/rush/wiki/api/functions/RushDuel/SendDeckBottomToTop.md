# RushDuel.SendDeckBottomToTop

Alias: `RD.SendDeckBottomToTop`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SendDeckBottomToTop(player, count)
```

## Description

Moves the lowest-sequence card in player's Deck to the top count times, looking up the current bottom card on each move.

### Upstream source comment

```text
将玩家卡组最下面的N张卡移到卡组最上面
```


## Source

[`Rush/Utilities/RDFunction.lua:145`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L145)

```lua
function RushDuel.SendDeckBottomToTop(player, count)
    local g = Duel.GetFieldGroup(player, LOCATION_DECK, 0)
    for i = 1, count do
        Duel.MoveSequence(g:GetMinGroup(Card.GetSequence):GetFirst(), 0)
    end
end
```
