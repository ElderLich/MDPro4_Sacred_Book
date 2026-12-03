# RushDuel.CostSendGraveSubToDeckBottom

Alias: `RD.CostSendGraveSubToDeckBottom`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendGraveSubToDeckBottom(filter, check, min, max, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a bottom-of-Deck cost for a GY subgroup satisfying check. The selection and payment enforce the subgroup restriction and show the chosen group to the opponent.

### Upstream source comment

```text
代价: 让墓地的卡返回卡组下面 (子卡片组)
```


## Source

[`Rush/Utilities/RDCost.lua:473`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L473)

```lua
function RushDuel.CostSendGraveSubToDeckBottom(filter, check, min, max, set_label_before, set_object_before,
    set_label_after, set_object_after)
    return RushDuel.CostSendGroupToDeckSort(filter, check, LOCATION_GRAVE, min, max, false, SEQ_DECKBOTTOM, false, true,
        set_label_before, set_object_before, set_label_after, set_object_after)
end
```
