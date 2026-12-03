# RushDuel.CostChangePosition

Alias: `RD.CostChangePosition`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostChangePosition(filter, min, max, position, except_self, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a cost that selects min to max matching cards in the player's Monster Zone and calls RD.ChangePosition with REASON_COST. The legality check counts candidates passing filter, so include any required starting position and ability to change it.

### Upstream source comment

```text
代价: 改变怪兽的表示形式
```


## Source

[`Rush/Utilities/RDCost.lua:497`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L497)

```lua
function RushDuel.CostChangePosition(filter, min, max, position, except_self, set_label_before, set_object_before,
    set_label_after, set_object_after)
    local action = RushDuel._private_action_change_position(position, set_label_before, set_object_before,
        set_label_after, set_object_after)
    return RushDuel._private_cost_select_match(HINTMSG_POSCHANGE, filter, LOCATION_MZONE, 0, min, max, except_self,
        action)
end
```
