# RushDuel.CostSendMZoneToDeckBottom

Alias: `RD.CostSendMZoneToDeckBottom`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendMZoneToDeckBottom(filter, min, max, except_self, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Returns a cost callback that selects from the player's Monster Zone, shows the selection and places it on the bottom of the Deck. When several cards need ordering, the paying player supplies the order.

### Upstream source comment

```text
代价: 让怪兽返回卡组下面
```


## Source

[`Rush/Utilities/RDCost.lua:395`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L395)

```lua
function RushDuel.CostSendMZoneToDeckBottom(filter, min, max, except_self, set_label_before, set_object_before,
    set_label_after, set_object_after)
    return RushDuel.CostSendMatchToDeckSort(filter, LOCATION_MZONE, min, max, except_self, SEQ_DECKBOTTOM, true, false,
        set_label_before, set_object_before, set_label_after, set_object_after)
end
```
