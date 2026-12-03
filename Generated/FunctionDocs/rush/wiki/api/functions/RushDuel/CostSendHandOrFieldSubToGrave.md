# RushDuel.CostSendHandOrFieldSubToGrave

Alias: `RD.CostSendHandOrFieldSubToGrave`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendHandOrFieldSubToGrave(filter, check, min, max, except_self, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a cost selecting a subgroup from the combined hand and field pool. Use check for restrictions on the group as a whole before sending its members to the GY.

### Upstream source comment

```text
代价: 把手卡·场上的卡送去墓地 (子卡片组)
```


## Source

[`Rush/Utilities/RDCost.lua:343`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L343)

```lua
function RushDuel.CostSendHandOrFieldSubToGrave(filter, check, min, max, except_self, set_label_before,
    set_object_before, set_label_after, set_object_after)
    return RushDuel.CostSendGroupToGrave(filter, check, LOCATION_HAND + LOCATION_ONFIELD, min, max, except_self, false,
        false, set_label_before, set_object_before, set_label_after, set_object_after)
end
```
