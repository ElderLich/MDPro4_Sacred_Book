# RushDuel.CostSendOnFieldToDeckBottom

Alias: `RD.CostSendOnFieldToDeckBottom`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendOnFieldToDeckBottom(filter, min, max, except_self, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a bottom-of-Deck cost using matching cards on the player's field. The selection hint shows the chosen cards and except_self can keep the handler out of the group.

### Upstream source comment

```text
代价: 让场上的卡返回卡组下面
```


## Source

[`Rush/Utilities/RDCost.lua:413`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L413)

```lua
function RushDuel.CostSendOnFieldToDeckBottom(filter, min, max, except_self, set_label_before, set_object_before,
    set_label_after, set_object_after)
    return RushDuel.CostSendMatchToDeckSort(filter, LOCATION_ONFIELD, min, max, except_self, SEQ_DECKBOTTOM, true,
        false, set_label_before, set_object_before, set_label_after, set_object_after)
end
```

## Used By

The Rush card-script index contains no direct reference to `RushDuel.CostSendOnFieldToDeckBottom`.
