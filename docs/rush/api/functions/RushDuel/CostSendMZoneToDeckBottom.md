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

## Used By

[Explore 5 Rush card scripts referencing `RushDuel.CostSendMZoneToDeckBottom`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CostSendMZoneToDeckBottom).

::: details Browse 5 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Jointech Catapult](/examples/rush-cards/120310061) | `120310061` | [Rush/Scripts/c120310061.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120310061.lua) | 1 |
| Kaien the Molten Martial Machine | `120294032` | [Rush/Scripts/c120294032.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120294032.lua) | 1 |
| Power Meter | `120294054` | [Rush/Scripts/c120294054.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120294054.lua) | 1 |
| Cyber Variation | `120278028` | [Rush/Scripts/c120278028.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120278028.lua) | 1 |
| Class-Change Mirror | `120238034` | [Rush/Scripts/c120238034.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120238034.lua) | 1 |

:::

## Script Examples

### Jointech Catapult (`120310061`)

Source: [Rush/Scripts/c120310061.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120310061.lua)

```lua
	return eg:IsExists(cm.confilter,1,nil,1-tp)
end
cm.cost=RD.CostSendMZoneToDeckBottom(cm.costfilter,1,1,false,nil,nil,function(g)
	if g:IsExists(Card.IsType,1,nil,TYPE_FUSION) then
		return 1
```

### Kaien the Molten Martial Machine (`120294032`)

Source: [Rush/Scripts/c120294032.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120294032.lua)

```lua
		and c:IsType(TYPE_EFFECT) and RD.IsCanBeSpecialSummoned(c,e,tp,POS_FACEUP)
end
cm.cost=RD.CostSendMZoneToDeckBottom(cm.costfilter,1,1)
function cm.condition(e,tp,eg,ep,ev,re,r,rp)
	return Duel.GetFieldGroupCount(tp,LOCATION_DECK,0)>9
```

### Power Meter (`120294054`)

Source: [Rush/Scripts/c120294054.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120294054.lua)

```lua
	return c:IsLevel(4) and c:IsRace(RACE_MACHINE) and RD.IsDefense(c,800)
end
cm.cost=RD.CostSendMZoneToDeckBottom(cm.costfilter,1,1)
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return Duel.IsExistingMatchingCard(cm.thfilter,tp,LOCATION_GRAVE,0,1,nil) end
```
