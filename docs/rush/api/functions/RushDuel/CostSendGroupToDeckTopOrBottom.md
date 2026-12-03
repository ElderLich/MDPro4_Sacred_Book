# RushDuel.CostSendGroupToDeckTopOrBottom

Alias: `RD.CostSendGroupToDeckTopOrBottom`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendGroupToDeckTopOrBottom(filter, check, field, min, max, except_self, top_desc, bottom_desc, hint_selection, confirm, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a cost for a subgroup satisfying check. Once it is selected, the player chooses one top-or-bottom option for the group using top_desc and bottom_desc.

### Upstream source comment

```text
代价: 选择子卡片组, 返回卡组上面或下面
```


## Source

[`Rush/Utilities/RDCost.lua:181`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L181)

```lua
function RushDuel.CostSendGroupToDeckTopOrBottom(filter, check, field, min, max, except_self, top_desc, bottom_desc,
    hint_selection, confirm, set_label_before, set_object_before, set_label_after, set_object_after)
    local action = RushDuel._private_action_send_deck_top_or_bottom(top_desc, bottom_desc, REASON_COST, hint_selection,
        confirm, set_label_before, set_object_before, set_label_after, set_object_after)
    return RushDuel._private_cost_select_group(HINTMSG_TODECK, filter, check, field, 0, min, max, except_self, action)
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.CostSendGraveSubToDeckTopOrBottom`](/rush/api/functions/RushDuel/CostSendGraveSubToDeckTopOrBottom).

```lua
return RushDuel.CostSendGroupToDeckTopOrBottom(filter, check, LOCATION_GRAVE, min, max, false, top_desc,
```

[Read the call in RDCost.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L487)
