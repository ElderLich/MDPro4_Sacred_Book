# RushDuel.CostSendGraveSubToDeckTopOrBottom

Alias: `RD.CostSendGraveSubToDeckTopOrBottom`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendGraveSubToDeckTopOrBottom(filter, check, min, max, top_desc, bottom_desc, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a GY cost with a whole-group restriction. After confirming the chosen subgroup, the player picks one destination using the supplied top and bottom option descriptions.

### Upstream source comment

```text
代价: 让墓地的卡返回卡组上面或下面 (子卡片组)
```


## Source

[`Rush/Utilities/RDCost.lua:485`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L485)

```lua
function RushDuel.CostSendGraveSubToDeckTopOrBottom(filter, check, min, max, top_desc, bottom_desc, set_label_before,
    set_object_before, set_label_after, set_object_after)
    return RushDuel.CostSendGroupToDeckTopOrBottom(filter, check, LOCATION_GRAVE, min, max, false, top_desc,
        bottom_desc, false, true, set_label_before, set_object_before, set_label_after, set_object_after)
end
```
