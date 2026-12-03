# RushDuel.CostSendOnFieldToGrave

Alias: `RD.CostSendOnFieldToGrave`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendOnFieldToGrave(filter, min, max, except_self, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Returns a cost callback that selects cards from the player's Monster and Spell &amp; Trap Zones and sends them to the GY. The filter supplies cost legality and except_self can exclude the handler.

### Upstream source comment

```text
代价: 把场上的卡送去墓地
```


## Source

[`Rush/Utilities/RDCost.lua:325`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L325)

```lua
function RushDuel.CostSendOnFieldToGrave(filter, min, max, except_self, set_label_before, set_object_before,
    set_label_after, set_object_after)
    return RushDuel.CostSendMatchToGrave(filter, LOCATION_ONFIELD, min, max, except_self, false, false,
        set_label_before, set_object_before, set_label_after, set_object_after)
end
```
