# RushDuel.CostSendOnFieldToDeck

Alias: `RD.CostSendOnFieldToDeck`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendOnFieldToDeck(filter, min, max, except_self, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Returns a cost that selects from the player's Monster and Spell &amp; Trap Zones, indicates the chosen cards and returns them with the shuffle sequence. The filter is responsible for Deck-return cost eligibility.

### Upstream source comment

```text
代价: 让场上的卡返回卡组
```


## Source

[`Rush/Utilities/RDCost.lua:407`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L407)

```lua
function RushDuel.CostSendOnFieldToDeck(filter, min, max, except_self, set_label_before, set_object_before,
    set_label_after, set_object_after)
    return RushDuel.CostSendMatchToDeckSort(filter, LOCATION_ONFIELD, min, max, except_self, SEQ_DECKSHUFFLE, true,
        false, set_label_before, set_object_before, set_label_after, set_object_after)
end
```
