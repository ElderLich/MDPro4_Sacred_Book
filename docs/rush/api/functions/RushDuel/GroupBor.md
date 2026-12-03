# RushDuel.GroupBor

Alias: `RD.GroupBor`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GroupBor(g, func, ...)
```

## Description

Returns the bitwise OR of func(card, ...) for every card in g, starting at zero. Use it to combine property masks across a Group.

### Upstream source comment

```text
对卡片组里的全部卡片作位或运算
```


## Source

[`Rush/Utilities/RDFunction.lua:79`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L79)

```lua
function RushDuel.GroupBor(g, func, ...)
    local result = 0
    local args = {...}
    g:ForEach(function(tc)
        result = result | func(tc, table.unpack(args))
    end)
    return result
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.GroupBor`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.GroupBor).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Imaginary Arc Turbulence](/examples/rush-cards/120196013) | `120196013` | [Rush/Scripts/c120196013.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120196013.lua) | 1 |

## Script Examples

### Imaginary Arc Turbulence (`120196013`)

Source: [Rush/Scripts/c120196013.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120196013.lua)

```lua
		if RD.ChangePosition(g,e,tp,REASON_EFFECT,POS_FACEUP_DEFENSE)~=0 then
			local sg=Duel.GetMatchingGroup(cm.exfilter,tp,LOCATION_GRAVE,0,nil)
			local race=RD.GroupBor(sg,Card.GetRace)
			if race~=0 then
				local desfilter=RD.Filter(cm.desfilter,race)
```
