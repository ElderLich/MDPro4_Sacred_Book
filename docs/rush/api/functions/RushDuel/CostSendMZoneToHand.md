# RushDuel.CostSendMZoneToHand

Alias: `RD.CostSendMZoneToHand`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendMZoneToHand(filter, min, max, except_self, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a cost to return selected monsters from the player's Monster Zone to their owners' hands. A successful move confirms the operated group to the opponent and can populate the effect's label data.

### Upstream source comment

```text
代价: 让怪兽返回手卡
```


## Source

[`Rush/Utilities/RDCost.lua:491`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L491)

```lua
function RushDuel.CostSendMZoneToHand(filter, min, max, except_self, set_label_before, set_object_before,
    set_label_after, set_object_after)
    return RushDuel.CostSendMatchToHand(filter, LOCATION_MZONE, min, max, except_self, false, true, set_label_before,
        set_object_before, set_label_after, set_object_after)
end
```

## Used By

[Explore 4 Rush card scripts referencing `RushDuel.CostSendMZoneToHand`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CostSendMZoneToHand).

::: details Browse 4 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| CAN - Melo:D | `120203010` | [Rush/Scripts/c120203010.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120203010.lua) | 1 |
| Jointech Spike Centipede | `120249007` | [Rush/Scripts/c120249007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120249007.lua) | 1 |
| Harpie Cielo | `120102003` | [Rush/Scripts/c120102003.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120102003.lua) | 1 |
| Giant Tiger Strike | `120247037` | [Rush/Scripts/c120247037.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120247037.lua) | 1 |

:::

## Script Examples

### CAN - Melo:D (`120203010`)

Source: [Rush/Scripts/c120203010.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120203010.lua)

```lua
	return c:IsType(TYPE_NORMAL) and c:IsLevel(1) and c:IsRace(RACE_PSYCHO) and c:IsAbleToHand()
end
cm.cost=RD.CostSendMZoneToHand(cm.costfilter,1,1,true)
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return Duel.IsExistingMatchingCard(cm.tdfilter,tp,0,LOCATION_ONFIELD,1,nil) end
```

### Jointech Spike Centipede (`120249007`)

Source: [Rush/Scripts/c120249007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120249007.lua)

```lua
		and c:IsRace(RACE_MACHINE) and RD.IsAbleToHandOrExtraAsCost(c)
end
cm.cost=RD.CostSendMZoneToHand(cm.costfilter,1,1,true)
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return Duel.IsExistingMatchingCard(nil,tp,0,LOCATION_MZONE,1,nil) end
```

### Harpie Cielo (`120102003`)

Source: [Rush/Scripts/c120102003.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120102003.lua)

```lua
	return c:IsCode(list[3]) and c:IsAbleToHand()
end
cm.cost=RD.CostSendMZoneToHand(cm.costfilter,1,1)
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return Duel.IsPlayerCanDiscardDeck(tp,3) end
```
