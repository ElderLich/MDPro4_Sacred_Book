# RushDuel.IsPreviousLevelBelow

Alias: `RD.IsPreviousLevelBelow`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPreviousLevelBelow(card, level)
```

## Description

Requires a positive previous on-field Level no greater than level. The lower bound excludes a previous Level of zero.

### Upstream source comment

```text
条件: 位置变化前的等级小于
```


## Source

[`Rush/Utilities/RDCondition.lua:222`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L222)

```lua
function RushDuel.IsPreviousLevelBelow(card, level)
    return card:GetPreviousLevelOnField() > 0 and card:GetPreviousLevelOnField() <= level
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.IsPreviousLevelBelow`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.IsPreviousLevelBelow).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Stardom Light | `120184003` | [Rush/Scripts/c120184003.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120184003.lua) | 1 |

## Script Examples

### Stardom Light (`120184003`)

Source: [Rush/Scripts/c120184003.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120184003.lua)

```lua
cm.cost=RD.CostSendMZoneToGrave(cm.costfilter,1,1,false,nil,nil,function(g)
	local tc=g:GetFirst()
	if RD.IsPreviousLevelBelow(tc,2) then
		return 20184003
	else
```
