# RushDuel.CostSendMZoneSubToGrave

Alias: `RD.CostSendMZoneSubToGrave`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendMZoneSubToGrave(filter, check, min, max, except_self, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a cost that selects a subgroup from the player's Monster Zone and sends it to the GY. Each candidate passes filter, the entire selection must pass check, and except_self controls whether the handler can be used.

### Upstream source comment

```text
代价: 把怪兽送去墓地 (子卡片组)
```


## Source

[`Rush/Utilities/RDCost.lua:319`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L319)

```lua
function RushDuel.CostSendMZoneSubToGrave(filter, check, min, max, except_self, set_label_before, set_object_before,
    set_label_after, set_object_after)
    return RushDuel.CostSendGroupToGrave(filter, check, LOCATION_MZONE, min, max, except_self, false, false,
        set_label_before, set_object_before, set_label_after, set_object_after)
end
```
