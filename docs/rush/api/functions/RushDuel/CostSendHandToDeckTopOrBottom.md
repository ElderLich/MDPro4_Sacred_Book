# RushDuel.CostSendHandToDeckTopOrBottom

Alias: `RD.CostSendHandToDeckTopOrBottom`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendHandToDeckTopOrBottom(filter, min, max, top_desc, bottom_desc, confirm, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a cost that selects other cards from the player's hand and offers one top-or-bottom choice for the group. The optional confirmation occurs before the destination choice.

### Upstream source comment

```text
代价: 把手卡返回卡组上面或下面
```


## Source

[`Rush/Utilities/RDCost.lua:437`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L437)

```lua
function RushDuel.CostSendHandToDeckTopOrBottom(filter, min, max, top_desc, bottom_desc, confirm, set_label_before, set_object_before,
    set_label_after, set_object_after)
    return RushDuel.CostSendMatchToDeckTopOrBottom(filter, LOCATION_HAND, min, max, true, top_desc, bottom_desc,
        false, confirm, set_label_before, set_object_before, set_label_after, set_object_after)
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.CostSendHandToDeckTopOrBottom`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CostSendHandToDeckTopOrBottom).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Shadowforce Explosion | `120300042` | [Rush/Scripts/c120300042.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120300042.lua) | 1 |

## Script Examples

### Shadowforce Explosion (`120300042`)

Source: [Rush/Scripts/c120300042.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120300042.lua)

```lua
	return RD.IsPlayerNoActivateInThisTurn(tp,list[1])
end
cm.cost=RD.CostSendHandToDeckTopOrBottom(Card.IsAbleToDeckAsCost,1,1,aux.Stringid(m,1),aux.Stringid(m,2),false)
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	local g=Duel.GetMatchingGroup(cm.filter,tp,LOCATION_GRAVE,0,nil)
```
