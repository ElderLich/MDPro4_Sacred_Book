# RushDuel.IsPreviousCode

Alias: `RD.IsPreviousCode`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPreviousCode(card, code)
```

## Description

Compares the first value returned by GetPreviousCodeOnField() with code. Use for an exact passcode check against the card's saved on-field state.

### Upstream source comment

```text
条件: 位置变化前的类型
```


## Source

[`Rush/Utilities/RDCondition.lua:198`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L198)

```lua
function RushDuel.IsPreviousCode(card, code)
    return card:GetPreviousCodeOnField() == code
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.IsPreviousCode`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.IsPreviousCode).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Archfiend's Revival | `120170062` | [Rush/Scripts/c120170062.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120170062.lua) | 1 |

## Script Examples

### Archfiend's Revival (`120170062`)

Source: [Rush/Scripts/c120170062.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120170062.lua)

```lua
--Activate
function cm.confilter(c,tp)
	return (RD.IsLegendCode(c,list[1]) or RD.IsPreviousCode(c,list[1]) or (
			RD.IsPreviousType(c,TYPE_NORMAL) and RD.IsPreviousLevelAbove(c,7) and RD.IsPreviousRace(c,RACE_FIEND)
		)) and RD.IsPreviousControler(c,tp) and c==Duel.GetAttackTarget()
```
