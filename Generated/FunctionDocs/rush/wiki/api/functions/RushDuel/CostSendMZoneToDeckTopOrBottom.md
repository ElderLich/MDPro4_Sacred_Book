# RushDuel.CostSendMZoneToDeckTopOrBottom

Alias: `RD.CostSendMZoneToDeckTopOrBottom`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendMZoneToDeckTopOrBottom(filter, min, max, top_desc, bottom_desc, except_self, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a cost that selects matching cards in the player's Monster Zone, shows the selection and offers the supplied top/bottom options. The choice applies to the whole selected group.

### Upstream source comment

```text
代价: 让怪兽返回卡组上面或下面
```


## Source

[`Rush/Utilities/RDCost.lua:401`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L401)

```lua
function RushDuel.CostSendMZoneToDeckTopOrBottom(filter, min, max, top_desc, bottom_desc, except_self, set_label_before,
    set_object_before, set_label_after, set_object_after)
    return RushDuel.CostSendMatchToDeckTopOrBottom(filter, LOCATION_MZONE, min, max, except_self, top_desc, bottom_desc,
        true, false, set_label_before, set_object_before, set_label_after, set_object_after)
end
```
