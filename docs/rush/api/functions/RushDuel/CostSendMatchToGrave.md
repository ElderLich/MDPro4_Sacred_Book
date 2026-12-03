# RushDuel.CostSendMatchToGrave

Alias: `RD.CostSendMatchToGrave`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendMatchToGrave(filter, field, min, max, except_self, hint_selection, confirm, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a cost that counts matching cards in the player's chosen locations at chk==0, then selects min to max and sends them to the GY with REASON_COST. The filter supplies movement eligibility and except_self can exclude the handler.

### Upstream source comment

```text
代价: 选择匹配卡片, 送去墓地
```


## Source

[`Rush/Utilities/RDCost.lua:146`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L146)

```lua
function RushDuel.CostSendMatchToGrave(filter, field, min, max, except_self, hint_selection, confirm, set_label_before,
    set_object_before, set_label_after, set_object_after)
    local action = RushDuel._private_action_send_grave(REASON_COST, hint_selection, confirm, set_label_before,
        set_object_before, set_label_after, set_object_after)
    return RushDuel._private_cost_select_match(HINTMSG_TOGRAVE, filter, field, 0, min, max, except_self, action)
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.CostSendHandToGrave`](/rush/api/functions/RushDuel/CostSendHandToGrave).

```lua
local cost = RushDuel.CostSendMatchToGrave(filter, LOCATION_HAND, min, max, true, false, false, set_label_before,
```

[Read the call in RDCost.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L301)

Also used by [`RushDuel.CostSendMZoneToGrave`](/rush/api/functions/RushDuel/CostSendMZoneToGrave), [`RushDuel.CostSendOnFieldToGrave`](/rush/api/functions/RushDuel/CostSendOnFieldToGrave), [`RushDuel.CostSendHandOrFieldToGrave`](/rush/api/functions/RushDuel/CostSendHandOrFieldToGrave).
