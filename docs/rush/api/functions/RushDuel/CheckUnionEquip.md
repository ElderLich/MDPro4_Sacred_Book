# RushDuel.CheckUnionEquip

Alias: `RD.CheckUnionEquip`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CheckUnionEquip(e, c, ec)
```

## Description

Returns true if any EFFECT_UNION_TARGET on the proposed Union card ec accepts monster c. Its predicate receives the monster, the registered Union effect and the requesting effect.

### Upstream source comment

```text
检查是否可以同盟装备
```


## Source

[`Rush/Utilities/RDUnion.lua:72`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDUnion.lua#L72)

```lua
function RushDuel.CheckUnionEquip(e, c, ec)
    local effects = {ec:IsHasEffect(EFFECT_UNION_TARGET)}
    for i, effect in ipairs(effects) do
        local value = effect:GetValue()
        if value(c, effect, e) then
            return true
        end
    end
    return false
end
```

## Used By

[Explore 3 Rush card scripts referencing `RushDuel.CheckUnionEquip`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CheckUnionEquip).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Lostream Shell | `120309039` | [Rush/Scripts/c120309039.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120309039.lua) | 1 |
| UMP Sky Forbia | `120306017` | [Rush/Scripts/c120306017.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306017.lua) | 1 |
| The Lauan Adventurers Are Go!! | `120306050` | [Rush/Scripts/c120306050.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306050.lua) | 1 |

## Script Examples

### Lostream Shell (`120309039`)

Source: [Rush/Scripts/c120309039.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120309039.lua)

```lua
function cm.exfilter(c,e,tc)
	return c:IsType(TYPE_UNION) and c:IsAttribute(ATTRIBUTE_WIND) and c:IsRace(RACE_SEASERPENT)
		and RD.CheckUnionEquip(e,tc,c)
end
cm.cost=RD.CostSendHandToGrave(cm.costfilter,1,1)
```

### UMP Sky Forbia (`120306017`)

Source: [Rush/Scripts/c120306017.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306017.lua)

```lua
function cm.filter(c,e,tc)
	return c:IsType(TYPE_UNION) and c:IsAttribute(ATTRIBUTE_WIND) and c:IsRace(RACE_PLANT)
		and RD.CheckUnionEquip(e,tc,c)
end
function cm.condition(e,tp,eg,ep,ev,re,r,rp)
```

### The Lauan Adventurers Are Go!! (`120306050`)

Source: [Rush/Scripts/c120306050.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306050.lua)

```lua
function cm.exfilter(c,e,tc)
	return c:IsType(TYPE_UNION) and c:IsAttribute(ATTRIBUTE_WIND) and c:IsRace(RACE_PLANT)
		and RD.CheckUnionEquip(e,tc,c)
end
cm.cost=RD.CostSendMatchToDeckSort(cm.costfilter,LOCATION_ONFIELD,1,1,true,SEQ_DECKBOTTOM,true,true)
```
