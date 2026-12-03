# RushDuel.CostSendHandToDeckTop

Alias: `RD.CostSendHandToDeckTop`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendHandToDeckTop(filter, min, max, confirm, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Returns a cost for placing selected cards from the player's hand on top of the Deck. The handler is excluded and confirm controls whether the opponent sees the cards first.

### Upstream source comment

```text
代价: 把手卡返回卡组上面
```


## Source

[`Rush/Utilities/RDCost.lua:425`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L425)

```lua
function RushDuel.CostSendHandToDeckTop(filter, min, max, confirm, set_label_before, set_object_before, set_label_after,
    set_object_after)
    return RushDuel.CostSendMatchToDeckSort(filter, LOCATION_HAND, min, max, true, SEQ_DECKTOP, false, confirm,
        set_label_before, set_object_before, set_label_after, set_object_after)
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.CostSendHandToDeckTop`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CostSendHandToDeckTop).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Cyber Search Dragon | `120109022` | [Rush/Scripts/c120109022.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120109022.lua) | 1 |

## Script Examples

### Cyber Search Dragon (`120109022`)

Source: [Rush/Scripts/c120109022.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120109022.lua)

```lua
	return c:IsCode(list[1]) and RD.IsCanBeSpecialSummoned(c,e,tp,POS_FACEUP)
end
cm.cost=RD.CostSendHandToDeckTop(Card.IsAbleToDeckAsCost,1,1,false)
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return Duel.GetMZoneCount(tp)>0
```
