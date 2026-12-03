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

## Used By

[Explore 1 Rush card script referencing `RushDuel.CostSendOnFieldToDeck`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CostSendOnFieldToDeck).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Coil Dragon of Desolation | `120192011` | [Rush/Scripts/c120192011.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120192011.lua) | 1 |

## Script Examples

### Coil Dragon of Desolation (`120192011`)

Source: [Rush/Scripts/c120192011.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120192011.lua)

```lua
	return c:IsFaceup() and c:IsLocation(LOCATION_FZONE) and c:IsAbleToDeckAsCost()
end
cm.cost=RD.CostSendOnFieldToDeck(cm.costfilter,1,1)
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return true end
```
