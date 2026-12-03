# RushDuel.CostSendGraveSubToDeck

Alias: `RD.CostSendGraveSubToDeck`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendGraveSubToDeck(filter, check, min, max, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Returns a cost that selects a legal subgroup from the player's GY, confirms the chosen cards to the opponent and returns them using the shuffle sequence. Use check to impose a requirement across the selected cards.

### Upstream source comment

```text
代价: 让墓地的卡返回卡组 (子卡片组)
```


## Source

[`Rush/Utilities/RDCost.lua:449`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L449)

```lua
function RushDuel.CostSendGraveSubToDeck(filter, check, min, max, set_label_before, set_object_before, set_label_after,
    set_object_after)
    return RushDuel.CostSendGroupToDeckSort(filter, check, LOCATION_GRAVE, min, max, false, SEQ_DECKSHUFFLE, false,
        true, set_label_before, set_object_before, set_label_after, set_object_after)
end
```
