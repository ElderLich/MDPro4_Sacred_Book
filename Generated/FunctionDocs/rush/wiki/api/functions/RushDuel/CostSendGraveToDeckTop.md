# RushDuel.CostSendGraveToDeckTop

Alias: `RD.CostSendGraveToDeckTop`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendGraveToDeckTop(filter, min, max, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a cost for placing matching cards from the player's GY on top of the Deck. It confirms the chosen group to the opponent and uses the top-ordering helper.

### Upstream source comment

```text
代价: 让墓地的卡返回卡组上面
```


## Source

[`Rush/Utilities/RDCost.lua:455`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L455)

```lua
function RushDuel.CostSendGraveToDeckTop(filter, min, max, set_label_before, set_object_before, set_label_after,
    set_object_after)
    return RushDuel.CostSendMatchToDeckSort(filter, LOCATION_GRAVE, min, max, false, SEQ_DECKTOP, false, true,
        set_label_before, set_object_before, set_label_after, set_object_after)
end
```
