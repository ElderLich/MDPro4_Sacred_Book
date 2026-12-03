# RushDuel.ValueDoubleTributeLvAttrRace

Alias: `RD.ValueDoubleTributeLvAttrRace`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ValueDoubleTributeLvAttrRace(level, attribute, race, ignore)
```

## Description

Builds a double-Tribute value callback that checks exact Level, Attribute and race on the monster to be Summoned. Double Twin Dragon passes (7, nil, RACE_DRAGON), so any Attribute qualifies for a Level 7 Dragon.

### Upstream source comment

```text
效果值: 双重解放 等级/属性/种族
```


## Source

[`Rush/Utilities/RDValue.lua:73`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDValue.lua#L73)

```lua
function RushDuel.ValueDoubleTributeLvAttrRace(level, attribute, race, ignore)
    return RushDuel.ValueDoubleTributeMix(ignore, nil, attribute, nil, level, race, nil, nil)
end
```

## Used By

[Explore 2 Rush card scripts referencing `RushDuel.ValueDoubleTributeLvAttrRace`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.ValueDoubleTributeLvAttrRace).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Darkness Doom Giant | `120253035` | [Rush/Scripts/c120253035.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120253035.lua) | 1 |
| Double Twin Dragon | `120231051` | [Rush/Scripts/c120231051.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120231051.lua) | 1 |

## Script Examples

### Darkness Doom Giant (`120253035`)

Source: [Rush/Scripts/c120253035.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120253035.lua)

```lua
end
--To Hand
cm.trival=RD.ValueDoubleTributeLvAttrRace(8,nil,RACE_GALAXY)
function cm.thfilter(c)
	return ((c:IsLevel(7,8) and c:IsRace(RACE_GALAXY)) or c:IsCode(list[2])) and c:IsAbleToHand()
```

### Double Twin Dragon (`120231051`)

Source: [Rush/Scripts/c120231051.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120231051.lua)

```lua
end
--Extra Tribute
cm.trival=RD.ValueDoubleTributeLvAttrRace(7,nil,RACE_DRAGON)
function cm.costfilter(c)
	return c:IsType(TYPE_MONSTER) and c:IsAbleToDeckOrExtraAsCost()
```
