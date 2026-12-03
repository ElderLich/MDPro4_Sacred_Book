# RushDuel.CostSendHandToDeckBottom

Alias: `RD.CostSendHandToDeckBottom`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendHandToDeckBottom(filter, min, max, confirm, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Returns a cost for placing selected cards from the player's hand on the bottom of the Deck. It excludes the handler and permits confirmation before the selected cards leave the hand.

### Upstream source comment

```text
代价: 把手卡返回卡组下面
```


## Source

[`Rush/Utilities/RDCost.lua:431`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L431)

```lua
function RushDuel.CostSendHandToDeckBottom(filter, min, max, confirm, set_label_before, set_object_before,
    set_label_after, set_object_after)
    return RushDuel.CostSendMatchToDeckSort(filter, LOCATION_HAND, min, max, true, SEQ_DECKBOTTOM, false, confirm,
        set_label_before, set_object_before, set_label_after, set_object_after)
end
```
