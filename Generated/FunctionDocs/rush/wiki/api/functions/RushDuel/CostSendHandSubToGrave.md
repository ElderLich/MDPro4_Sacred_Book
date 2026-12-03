# RushDuel.CostSendHandSubToGrave

Alias: `RD.CostSendHandSubToGrave`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendHandSubToGrave(filter, check, min, max, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a cost to send a qualifying subgroup of the player's other hand cards to the GY. RD.NoCostCheck can waive payment when EFFECT_NO_COST_SEND_HAND_TO_GRAVE applies.

### Upstream source comment

```text
代价: 把手卡送去墓地 (子卡片组)
```


## Source

[`Rush/Utilities/RDCost.lua:306`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L306)

```lua
function RushDuel.CostSendHandSubToGrave(filter, check, min, max, set_label_before, set_object_before, set_label_after,
    set_object_after)
    local cost = RushDuel.CostSendGroupToGrave(filter, check, LOCATION_HAND, min, max, true, false, false,
        set_label_before, set_object_before, set_label_after, set_object_after)
    return RushDuel.NoCostCheck(cost, EFFECT_NO_COST_SEND_HAND_TO_GRAVE)
end
```
