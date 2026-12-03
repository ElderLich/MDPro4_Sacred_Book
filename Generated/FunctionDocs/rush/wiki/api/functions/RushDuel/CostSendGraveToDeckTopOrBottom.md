# RushDuel.CostSendGraveToDeckTopOrBottom

Alias: `RD.CostSendGraveToDeckTopOrBottom`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendGraveToDeckTopOrBottom(filter, min, max, top_desc, bottom_desc, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Returns a cost that confirms the selected GY cards to the opponent and prompts the paying player to choose top or bottom for the group.

### Upstream source comment

```text
代价: 让墓地的卡返回卡组上面或下面
```


## Source

[`Rush/Utilities/RDCost.lua:479`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L479)

```lua
function RushDuel.CostSendGraveToDeckTopOrBottom(filter, min, max, top_desc, bottom_desc, set_label_before,
    set_object_before, set_label_after, set_object_after)
    return RushDuel.CostSendMatchToDeckTopOrBottom(filter, LOCATION_GRAVE, min, max, false, top_desc, bottom_desc,
        false, true, set_label_before, set_object_before, set_label_after, set_object_after)
end
```
