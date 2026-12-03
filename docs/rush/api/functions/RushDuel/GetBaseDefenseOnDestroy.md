# RushDuel.GetBaseDefenseOnDestroy

Alias: `RD.GetBaseDefenseOnDestroy`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GetBaseDefenseOnDestroy(c)
```

## Description

Returns zero when the card was destroyed in Maximum Mode. Otherwise returns its printed DEF, with a minimum of zero.

### Upstream source comment

```text
获取被破坏时的基础守备力
```


## Source

[`Rush/Utilities/RDFunction.lua:199`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L199)

```lua
function RushDuel.GetBaseDefenseOnDestroy(c)
    local def
    if RushDuel.IsPreviousMaximumMode(c) and c:IsReason(REASON_DESTROY) then
        def = 0
    else
        def = c:GetTextDefense()
    end
    return math.max(0, def)
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.GetBaseDefenseOnDestroy`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.GetBaseDefenseOnDestroy).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Evil HERO Inferno Wing | `120311022` | [Rush/Scripts/c120311022.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120311022.lua) | 1 |

## Script Examples

### Evil HERO Inferno Wing (`120311022`)

Source: [Rush/Scripts/c120311022.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120311022.lua)

```lua
	if tc then
		local atk=RD.GetBaseAttackOnDestroy(tc)
		local def=RD.GetBaseDefenseOnDestroy(tc)
		local dam=math.max(atk,def)
		Duel.Hint(HINT_CARD,0,m)
```
