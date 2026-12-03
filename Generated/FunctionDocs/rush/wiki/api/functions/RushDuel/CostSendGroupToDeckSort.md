# RushDuel.CostSendGroupToDeckSort

Alias: `RD.CostSendGroupToDeckSort`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendGroupToDeckSort(filter, check, field, min, max, except_self, sequence, hint_selection, confirm, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Returns a cost callback that requires a legal subgroup and lets the player choose one to return to the Deck. The sequence determines shuffle, top or bottom placement, and optional callbacks record the groups before and after movement.

### Upstream source comment

```text
代价: 选择子卡片组, 返回卡组 (排序)
```


## Source

[`Rush/Utilities/RDCost.lua:167`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L167)

```lua
function RushDuel.CostSendGroupToDeckSort(filter, check, field, min, max, except_self, sequence, hint_selection,
    confirm, set_label_before, set_object_before, set_label_after, set_object_after)
    local action = RushDuel._private_action_send_deck_sort(sequence, REASON_COST, hint_selection, confirm,
        set_label_before, set_object_before, set_label_after, set_object_after)
    return RushDuel._private_cost_select_group(HINTMSG_TODECK, filter, check, field, 0, min, max, except_self, action)
end
```
