# RushDuel.CostSendMatchToHand

Alias: `RD.CostSendMatchToHand`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendMatchToHand(filter, field, min, max, except_self, hint_selection, confirm, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Returns a cost callback that selects matching cards in the specified locations and sends them to their owners' hands. With confirm enabled it reveals the operated cards to the opponent after movement. This implementation displays the HINTMSG_TOGRAVE selection prompt.

### Upstream source comment

```text
代价: 选择匹配卡片, 返回手卡
```


## Source

[`Rush/Utilities/RDCost.lua:188`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L188)

```lua
function RushDuel.CostSendMatchToHand(filter, field, min, max, except_self, hint_selection, confirm, set_label_before,
    set_object_before, set_label_after, set_object_after)
    local action = RushDuel._private_action_send_hand(REASON_COST, hint_selection, confirm, set_label_before,
        set_object_before, set_label_after, set_object_after)
    return RushDuel._private_cost_select_match(HINTMSG_TOGRAVE, filter, field, 0, min, max, except_self, action)
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.CostSendMZoneToHand`](/rush/api/functions/RushDuel/CostSendMZoneToHand).

```lua
return RushDuel.CostSendMatchToHand(filter, LOCATION_MZONE, min, max, except_self, false, true, set_label_before,
```

[Read the call in RDCost.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L493)
