# RushDuel.ConditionFlipMainPhase

Alias: `RD.ConditionFlipMainPhase`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ConditionFlipMainPhase(e)
```

## Description

Effect-condition callback that checks FLAG_FLIP_MAIN_PHASE on the effect handler. Register it with SetCondition to require a flip during the current Main Phase.

### Upstream source comment

```text
通用条件: 这张卡反转的自己主要阶段
```


## Source

[`Rush/Utilities/RDCondition.lua:444`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L444)

```lua
function RushDuel.ConditionFlipMainPhase(e)
	return RushDuel.IsFlipMainPhase(e:GetHandler())
end
```

## Used By

[Explore 3 Rush card scripts referencing `RushDuel.ConditionFlipMainPhase`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.ConditionFlipMainPhase).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Magician of Faith | `120307006` | [Rush/Scripts/c120307006.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120307006.lua) | 1 |
| Mask of Darkness | `120307007` | [Rush/Scripts/c120307007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120307007.lua) | 1 |
| Penguin Soldier | `120307022` | [Rush/Scripts/c120307022.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120307022.lua) | 1 |

## Script Examples

### Magician of Faith (`120307006`)

Source: [Rush/Scripts/c120307006.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120307006.lua)

```lua
	e1:SetType(EFFECT_TYPE_IGNITION)
	e1:SetRange(LOCATION_MZONE)
	e1:SetCondition(RD.ConditionFlipMainPhase)
	e1:SetTarget(cm.target)
	e1:SetOperation(cm.operation)
```

### Mask of Darkness (`120307007`)

Source: [Rush/Scripts/c120307007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120307007.lua)

```lua
	e1:SetType(EFFECT_TYPE_IGNITION)
	e1:SetRange(LOCATION_MZONE)
	e1:SetCondition(RD.ConditionFlipMainPhase)
	e1:SetTarget(cm.target)
	e1:SetOperation(cm.operation)
```

### Penguin Soldier (`120307022`)

Source: [Rush/Scripts/c120307022.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120307022.lua)

```lua
	e1:SetType(EFFECT_TYPE_IGNITION)
	e1:SetRange(LOCATION_MZONE)
	e1:SetCondition(RD.ConditionFlipMainPhase)
	e1:SetTarget(cm.target)
	e1:SetOperation(cm.operation)
```
