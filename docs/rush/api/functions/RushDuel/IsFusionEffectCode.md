# RushDuel.IsFusionEffectCode

Alias: `RD.IsFusionEffectCode`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsFusionEffectCode(code)
```

## Description

Checks whether the handler of RD.CurrentFusionEffect has the supplied passcode. Returns false outside a Rush Fusion effect context.

### Upstream source comment

```text
条件: 当前的融合效果的卡片编号
```


## Source

[`Rush/Utilities/RDCondition.lua:144`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L144)

```lua
function RushDuel.IsFusionEffectCode(code)
    if RD.CurrentFusionEffect then
        return RD.CurrentFusionEffect:GetHandler():IsCode(code)
    end
    return false
end
```

## Used By

[Explore 2 Rush card scripts referencing `RushDuel.IsFusionEffectCode`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.IsFusionEffectCode).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Variable Stellariser | `120277007` | [Rush/Scripts/c120277007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120277007.lua) | 1 |
| Tama Bond | `120285053` | [Rush/Scripts/c120285053.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120285053.lua) | 1 |

## Script Examples

### Variable Stellariser (`120277007`)

Source: [Rush/Scripts/c120277007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120277007.lua)

```lua
end
function cm.fucon(e)
	return RD.IsFusionEffectCode(list[1])
end
```

### Tama Bond (`120285053`)

Source: [Rush/Scripts/c120285053.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120285053.lua)

```lua
function cm.codetg(e,c)
	-- 临时解决办法: 使用"蛋球结合"时，赋予额外的融合卡号
	return RD.IsFusionEffectCode(120285053)
		and c:IsLevel(7) and c:IsAttribute(ATTRIBUTE_EARTH) and c:IsRace(RACE_MACHINE)
end
```
