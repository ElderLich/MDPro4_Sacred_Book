# RushDuel.CostSendMZoneToDeck

Alias: `RD.CostSendMZoneToDeck`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendMZoneToDeck(filter, min, max, except_self, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a cost that selects matching cards in the player's Monster Zone, shows the selection with Duel.HintSelection and returns it using the shuffle sequence. Set except_self when the activating monster cannot pay for itself.

### Upstream source comment

```text
代价: 让怪兽返回卡组
```


## Source

[`Rush/Utilities/RDCost.lua:389`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L389)

```lua
function RushDuel.CostSendMZoneToDeck(filter, min, max, except_self, set_label_before, set_object_before,
    set_label_after, set_object_after)
    return RushDuel.CostSendMatchToDeckSort(filter, LOCATION_MZONE, min, max, except_self, SEQ_DECKSHUFFLE, true, false,
        set_label_before, set_object_before, set_label_after, set_object_after)
end
```

## Used By

The Rush card-script index contains no direct reference to `RushDuel.CostSendMZoneToDeck`.
