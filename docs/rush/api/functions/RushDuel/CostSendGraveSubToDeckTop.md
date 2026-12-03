# RushDuel.CostSendGraveSubToDeckTop

Alias: `RD.CostSendGraveSubToDeckTop`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendGraveSubToDeckTop(filter, check, min, max, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Returns a cost that requires a complete GY subgroup satisfying check before activation. It confirms the chosen cards to the opponent and places them on top of the Deck.

### Upstream source comment

```text
代价: 让墓地的卡返回卡组上面 (子卡片组)
```


## Source

[`Rush/Utilities/RDCost.lua:461`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L461)

```lua
function RushDuel.CostSendGraveSubToDeckTop(filter, check, min, max, set_label_before, set_object_before,
    set_label_after, set_object_after)
    return RushDuel.CostSendGroupToDeckSort(filter, check, LOCATION_GRAVE, min, max, false, SEQ_DECKTOP, false, true,
        set_label_before, set_object_before, set_label_after, set_object_after)
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.CostSendGraveSubToDeckTop`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CostSendGraveSubToDeckTop).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Wish of the Skysavior](/examples/rush-cards/120253064) | `120253064` | [Rush/Scripts/c120253064.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120253064.lua) | 1 |

## Script Examples

### Wish of the Skysavior (`120253064`)

Source: [Rush/Scripts/c120253064.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120253064.lua)

```lua
	return eg:IsExists(cm.confilter,1,nil,1-tp)
end
cm.cost=RD.CostSendGraveSubToDeckTop(cm.costfilter,cm.costcheck,2,2)
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return Duel.IsExistingMatchingCard(Card.IsAbleToDeck,tp,0,LOCATION_MZONE,1,nil) end
```
