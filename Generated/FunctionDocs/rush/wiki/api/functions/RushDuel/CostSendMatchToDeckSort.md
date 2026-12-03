# RushDuel.CostSendMatchToDeckSort

Alias: `RD.CostSendMatchToDeckSort`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendMatchToDeckSort(filter, field, min, max, except_self, sequence, hint_selection, confirm, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a cost that selects eligible cards in the player's field mask and returns them using sequence. Top and bottom use the ordering helpers, while the shuffle sequence goes through Duel.SendtoDeck. The callbacks receive the selected or operated Group.

### Upstream source comment

```text
代价: 选择匹配卡片, 返回卡组 (排序)
```


## Source

[`Rush/Utilities/RDCost.lua:160`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L160)

```lua
function RushDuel.CostSendMatchToDeckSort(filter, field, min, max, except_self, sequence, hint_selection, confirm,
    set_label_before, set_object_before, set_label_after, set_object_after)
    local action = RushDuel._private_action_send_deck_sort(sequence, REASON_COST, hint_selection, confirm,
        set_label_before, set_object_before, set_label_after, set_object_after)
    return RushDuel._private_cost_select_match(HINTMSG_TODECK, filter, field, 0, min, max, except_self, action)
end
```
