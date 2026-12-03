# RushDuel.CostSendGraveToDeckTopOrBottom

Alias: `RD.CostSendGraveToDeckTopOrBottom`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendGraveToDeckTopOrBottom(filter, min, max, top_desc, bottom_desc, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Returns a cost that confirms the selected GY cards to the opponent and prompts the paying player to choose top or bottom for the group.

### Upstream source comment

```text
代价: 让墓地的卡返回卡组上面或下面
```


## Source

[`Rush/Utilities/RDCost.lua:479`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L479)

```lua
function RushDuel.CostSendGraveToDeckTopOrBottom(filter, min, max, top_desc, bottom_desc, set_label_before,
    set_object_before, set_label_after, set_object_after)
    return RushDuel.CostSendMatchToDeckTopOrBottom(filter, LOCATION_GRAVE, min, max, false, top_desc, bottom_desc,
        false, true, set_label_before, set_object_before, set_label_after, set_object_after)
end
```

## Used By

[Explore 7 Rush card scripts referencing `RushDuel.CostSendGraveToDeckTopOrBottom`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CostSendGraveToDeckTopOrBottom).

::: details Browse 7 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Volcalizing Salamandeus](/examples/rush-cards/120272039) | `120272039` | [Rush/Scripts/c120272039.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120272039.lua) | 1 |
| Destructor Soldier Canteen | `120264013` | [Rush/Scripts/c120264013.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120264013.lua) | 1 |
| Splendid Slash | `120254070` | [Rush/Scripts/c120254070.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120254070.lua) | 1 |
| Hyper Ritzy King Rex | `120196037` | [Rush/Scripts/c120196037.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120196037.lua) | 1 |
| Galactiara FUSE Eve | `120244034` | [Rush/Scripts/c120244034.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120244034.lua) | 1 |
| Axtion Melody the Music Princess | `120247020` | [Rush/Scripts/c120247020.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120247020.lua) | 1 |
| Ether F Striker | `120205044` | [Rush/Scripts/c120205044.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120205044.lua) | 1 |

:::

## Script Examples

### Volcalizing Salamandeus (`120272039`)

Source: [Rush/Scripts/c120272039.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120272039.lua)

```lua
	return c:IsType(TYPE_MAXIMUM) and c:IsAbleToDeckOrExtraAsCost()
end
cm.cost=RD.CostSendGraveToDeckTopOrBottom(cm.costfilter,3,3,aux.Stringid(m,1),aux.Stringid(m,2))
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return Duel.IsExistingMatchingCard(Card.IsFaceup,tp,0,LOCATION_MZONE,1,nil) end
```

### Destructor Soldier Canteen (`120264013`)

Source: [Rush/Scripts/c120264013.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120264013.lua)

```lua
	return (c:IsCode(list[1]) or (c:IsType(TYPE_NORMAL) and c:IsRace(RACE_WYRM))) and c:IsAbleToHand()
end
cm.cost=RD.CostSendGraveToDeckTopOrBottom(cm.costfilter,1,1,aux.Stringid(m,1),aux.Stringid(m,2),nil,nil,function(g)
	return g:GetFirst():GetCode()
end)
```

### Splendid Slash (`120254070`)

Source: [Rush/Scripts/c120254070.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120254070.lua)

```lua
	return eg:IsExists(cm.confilter,1,nil,tp,rp)
end
cm.cost=RD.CostSendGraveToDeckTopOrBottom(cm.costfilter,1,1,aux.Stringid(m,1),aux.Stringid(m,2))
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return Duel.IsExistingMatchingCard(Card.IsAbleToDeck,tp,0,LOCATION_ONFIELD,1,nil) end
```
