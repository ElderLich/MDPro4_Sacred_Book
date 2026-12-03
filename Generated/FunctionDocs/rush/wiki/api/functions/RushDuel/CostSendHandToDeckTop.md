# RushDuel.CostSendHandToDeckTop

Alias: `RD.CostSendHandToDeckTop`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendHandToDeckTop(filter, min, max, confirm, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Returns a cost for placing selected cards from the player's hand on top of the Deck. The handler is excluded and confirm controls whether the opponent sees the cards first.

### Upstream source comment

```text
代价: 把手卡返回卡组上面
```


## Source

[`Rush/Utilities/RDCost.lua:425`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L425)

```lua
function RushDuel.CostSendHandToDeckTop(filter, min, max, confirm, set_label_before, set_object_before, set_label_after,
    set_object_after)
    return RushDuel.CostSendMatchToDeckSort(filter, LOCATION_HAND, min, max, true, SEQ_DECKTOP, false, confirm,
        set_label_before, set_object_before, set_label_after, set_object_after)
end
```
