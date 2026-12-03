# RushDuel.CostSendOnFieldSubToGrave

Alias: `RD.CostSendOnFieldSubToGrave`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendOnFieldSubToGrave(filter, check, min, max, except_self, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a cost for a qualifying subgroup from the player's field. Check receives the selected Group and event arguments, so it can enforce a joint requirement across Monster and Spell &amp; Trap Zones.

### Upstream source comment

```text
代价: 把场上的卡送去墓地 (子卡片组)
```


## Source

[`Rush/Utilities/RDCost.lua:331`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L331)

```lua
function RushDuel.CostSendOnFieldSubToGrave(filter, check, min, max, except_self, set_label_before, set_object_before,
    set_label_after, set_object_after)
    return RushDuel.CostSendGroupToGrave(filter, check, LOCATION_ONFIELD, min, max, except_self, false, false,
        set_label_before, set_object_before, set_label_after, set_object_after)
end
```

## Used By

[Explore 2 Rush card scripts referencing `RushDuel.CostSendOnFieldSubToGrave`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CostSendOnFieldSubToGrave).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Rising HERO Reglam | `120304024` | [Rush/Scripts/c120304024.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304024.lua) | 1 |
| Ultimate Flag Beast Aim Eagle | `120193003` | [Rush/Scripts/c120193003.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120193003.lua) | 1 |

## Script Examples

### Rising HERO Reglam (`120304024`)

Source: [Rush/Scripts/c120304024.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304024.lua)

```lua
		and RD.IsCanBeSpecialSummoned(c,e,tp,POS_FACEUP)
end
cm.cost=RD.CostSendOnFieldSubToGrave(cm.costfilter,cm.costcheck,2,2,false)
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return Duel.GetMZoneCount(tp,e:GetHandler())>0
```

### Ultimate Flag Beast Aim Eagle (`120193003`)

Source: [Rush/Scripts/c120193003.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120193003.lua)

```lua
	return Duel.IsExistingMatchingCard(cm.confilter,tp,0,LOCATION_MZONE,1,nil)
end
cm.cost=RD.CostSendOnFieldSubToGrave(cm.costfilter,cm.costcheck,2,2,false)
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return Duel.GetMZoneCount(tp,e:GetHandler())>0
```
