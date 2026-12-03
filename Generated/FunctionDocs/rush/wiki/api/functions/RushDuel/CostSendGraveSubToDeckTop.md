# RushDuel.CostSendGraveSubToDeckTop

Alias: `RD.CostSendGraveSubToDeckTop`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendGraveSubToDeckTop(filter, check, min, max, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Returns a cost that requires a complete GY subgroup satisfying check before activation. It confirms the chosen cards to the opponent and places them on top of the Deck.

### Upstream source comment

```text
代价: 让墓地的卡返回卡组上面 (子卡片组)
```


## Source

[`Rush/Utilities/RDCost.lua:461`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L461)

```lua
function RushDuel.CostSendGraveSubToDeckTop(filter, check, min, max, set_label_before, set_object_before,
    set_label_after, set_object_after)
    return RushDuel.CostSendGroupToDeckSort(filter, check, LOCATION_GRAVE, min, max, false, SEQ_DECKTOP, false, true,
        set_label_before, set_object_before, set_label_after, set_object_after)
end
```
