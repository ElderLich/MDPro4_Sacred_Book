# RushDuel.CostSendHandToDeck

Alias: `RD.CostSendHandToDeck`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendHandToDeck(filter, min, max, confirm, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a shuffle-into-Deck cost using the player's hand, always excluding the effect handler. Set confirm to reveal the selected group to the opponent before returning it.

### Upstream source comment

```text
代价: 把手卡返回卡组
```


## Source

[`Rush/Utilities/RDCost.lua:419`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L419)

```lua
function RushDuel.CostSendHandToDeck(filter, min, max, confirm, set_label_before, set_object_before, set_label_after,
    set_object_after)
    return RushDuel.CostSendMatchToDeckSort(filter, LOCATION_HAND, min, max, true, SEQ_DECKSHUFFLE, false, confirm,
        set_label_before, set_object_before, set_label_after, set_object_after)
end
```
