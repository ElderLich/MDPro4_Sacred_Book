# RushDuel.CostSendMatchToDeckTopOrBottom

Alias: `RD.CostSendMatchToDeckTopOrBottom`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendMatchToDeckTopOrBottom(filter, field, min, max, except_self, top_desc, bottom_desc, hint_selection, confirm, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a cost that selects matching cards and then shows the two descriptions in top/bottom order. The player chooses the destination for the selected group, which is returned using REASON_COST.

### Upstream source comment

```text
代价: 选择匹配卡片, 返回卡组上面或下面
```


## Source

[`Rush/Utilities/RDCost.lua:174`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L174)

```lua
function RushDuel.CostSendMatchToDeckTopOrBottom(filter, field, min, max, except_self, top_desc, bottom_desc,
    hint_selection, confirm, set_label_before, set_object_before, set_label_after, set_object_after)
    local action = RushDuel._private_action_send_deck_top_or_bottom(top_desc, bottom_desc, REASON_COST, hint_selection,
        confirm, set_label_before, set_object_before, set_label_after, set_object_after)
    return RushDuel._private_cost_select_match(HINTMSG_TODECK, filter, field, 0, min, max, except_self, action)
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.CostSendMZoneToDeckTopOrBottom`](/rush/api/functions/RushDuel/CostSendMZoneToDeckTopOrBottom).

```lua
return RushDuel.CostSendMatchToDeckTopOrBottom(filter, LOCATION_MZONE, min, max, except_self, top_desc, bottom_desc,
```

[Read the call in RDCost.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L403)

Also used by [`RushDuel.CostSendHandToDeckTopOrBottom`](/rush/api/functions/RushDuel/CostSendHandToDeckTopOrBottom), [`RushDuel.CostSendGraveToDeckTopOrBottom`](/rush/api/functions/RushDuel/CostSendGraveToDeckTopOrBottom).
