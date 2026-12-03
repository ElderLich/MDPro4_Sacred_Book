# RushDuel.CostSendOnFieldSubToGrave

Alias: `RD.CostSendOnFieldSubToGrave`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendOnFieldSubToGrave(filter, check, min, max, except_self, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a cost for a qualifying subgroup from the player's field. Check receives the selected Group and event arguments, so it can enforce a joint requirement across Monster and Spell &amp; Trap Zones.

### Upstream source comment

```text
代价: 把场上的卡送去墓地 (子卡片组)
```


## Source

[`Rush/Utilities/RDCost.lua:331`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L331)

```lua
function RushDuel.CostSendOnFieldSubToGrave(filter, check, min, max, except_self, set_label_before, set_object_before,
    set_label_after, set_object_after)
    return RushDuel.CostSendGroupToGrave(filter, check, LOCATION_ONFIELD, min, max, except_self, false, false,
        set_label_before, set_object_before, set_label_after, set_object_after)
end
```
