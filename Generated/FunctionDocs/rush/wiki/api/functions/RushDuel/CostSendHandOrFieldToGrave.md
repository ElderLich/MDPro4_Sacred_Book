# RushDuel.CostSendHandOrFieldToGrave

Alias: `RD.CostSendHandOrFieldToGrave`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendHandOrFieldToGrave(filter, min, max, except_self, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a cost allowing eligible cards from the player's hand and field in one selection. It sends the chosen cards with REASON_COST and can exclude the handler using except_self.

### Upstream source comment

```text
代价: 把手卡·场上的卡送去墓地
```


## Source

[`Rush/Utilities/RDCost.lua:337`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L337)

```lua
function RushDuel.CostSendHandOrFieldToGrave(filter, min, max, except_self, set_label_before, set_object_before,
    set_label_after, set_object_after)
    return RushDuel.CostSendMatchToGrave(filter, LOCATION_HAND + LOCATION_ONFIELD, min, max, except_self, false, false,
        set_label_before, set_object_before, set_label_after, set_object_after)
end
```
