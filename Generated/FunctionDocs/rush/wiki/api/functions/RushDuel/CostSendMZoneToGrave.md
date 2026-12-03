# RushDuel.CostSendMZoneToGrave

Alias: `RD.CostSendMZoneToGrave`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendMZoneToGrave(filter, min, max, except_self, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Returns a cost for sending min to max matching cards from the player's Monster Zone to the GY. Use except_self to exclude the handler and include cost legality in filter.

### Upstream source comment

```text
代价: 把怪兽送去墓地
```


## Source

[`Rush/Utilities/RDCost.lua:313`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L313)

```lua
function RushDuel.CostSendMZoneToGrave(filter, min, max, except_self, set_label_before, set_object_before,
    set_label_after, set_object_after)
    return RushDuel.CostSendMatchToGrave(filter, LOCATION_MZONE, min, max, except_self, false, false, set_label_before,
        set_object_before, set_label_after, set_object_after)
end
```
