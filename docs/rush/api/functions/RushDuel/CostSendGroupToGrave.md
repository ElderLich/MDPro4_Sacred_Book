# RushDuel.CostSendGroupToGrave

Alias: `RD.CostSendGroupToGrave`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendGroupToGrave(filter, check, field, min, max, except_self, hint_selection, confirm, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a GY cost for cards whose selected Group must also pass check. The callback tests for a legal subgroup before activation and enforces the same check during selection. Optional label callbacks can save information before and after the send.

### Upstream source comment

```text
代价: 选择子卡片组, 送去墓地
```


## Source

[`Rush/Utilities/RDCost.lua:153`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L153)

```lua
function RushDuel.CostSendGroupToGrave(filter, check, field, min, max, except_self, hint_selection, confirm,
    set_label_before, set_object_before, set_label_after, set_object_after)
    local action = RushDuel._private_action_send_grave(REASON_COST, hint_selection, confirm, set_label_before,
        set_object_before, set_label_after, set_object_after)
    return RushDuel._private_cost_select_group(HINTMSG_TOGRAVE, filter, check, field, 0, min, max, except_self, action)
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.CostSendHandSubToGrave`](/rush/api/functions/RushDuel/CostSendHandSubToGrave).

```lua
local cost = RushDuel.CostSendGroupToGrave(filter, check, LOCATION_HAND, min, max, true, false, false,
```

[Read the call in RDCost.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L308)

Also used by [`RushDuel.CostSendMZoneSubToGrave`](/rush/api/functions/RushDuel/CostSendMZoneSubToGrave), [`RushDuel.CostSendOnFieldSubToGrave`](/rush/api/functions/RushDuel/CostSendOnFieldSubToGrave), [`RushDuel.CostSendHandOrFieldSubToGrave`](/rush/api/functions/RushDuel/CostSendHandOrFieldSubToGrave).
