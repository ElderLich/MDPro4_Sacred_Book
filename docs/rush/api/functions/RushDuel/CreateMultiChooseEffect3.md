# RushDuel.CreateMultiChooseEffect3

Alias: `RD.CreateMultiChooseEffect3`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateMultiChooseEffect3(card, condition, cost, hint1, target1, operation1, hint2, target2, operation2, hint3, target3, operation3)
```

## Description

Registers and returns three Monster Zone Ignition Effects with a common condition and cost. Each option uses its own description, target, and operation.

### Upstream source comment

```text
创建效果: 选择效果 (3项)
```


## Source

[`Rush/Utilities/RDBase.lua:217`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDBase.lua#L217)

::: details Read the full Lua implementation

```lua
function RushDuel.CreateMultiChooseEffect3(card, condition, cost, hint1, target1, operation1, hint2, target2, operation2, hint3, target3, operation3)
    local e1 = Effect.CreateEffect(card)
    e1:SetType(EFFECT_TYPE_IGNITION)
    e1:SetRange(LOCATION_MZONE)
    if condition ~= nil then
        e1:SetCondition(condition)
    end
    if cost ~= nil then
        e1:SetCost(cost)
    end
    local e2 = e1:Clone()
    local e3 = e1:Clone()
    e1:SetDescription(hint1)
    e2:SetDescription(hint2)
    e3:SetDescription(hint3)
    e1:SetTarget(RushDuel.MultiChooseEffectTarget(target1))
    e2:SetTarget(RushDuel.MultiChooseEffectTarget(target2))
    e3:SetTarget(RushDuel.MultiChooseEffectTarget(target3))
    e1:SetOperation(operation1)
    e2:SetOperation(operation2)
    e3:SetOperation(operation3)
    card:RegisterEffect(e1)
    card:RegisterEffect(e2)
    card:RegisterEffect(e3)
    return e1, e2, e3
end
```

:::

## Used By

[Explore 1 Rush card script referencing `RushDuel.CreateMultiChooseEffect3`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CreateMultiChooseEffect3).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Digracheon the Skysavior Radiaknight | `120301036` | [Rush/Scripts/c120301036.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120301036.lua) | 1 |

## Script Examples

### Digracheon the Skysavior Radiaknight (`120301036`)

Source: [Rush/Scripts/c120301036.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120301036.lua)

```lua
	RD.AddFusionProcedure(c,cm.matfilter,list[1],list[2])
	--Multi-Choose Effect
	local e1,e2,e3=RD.CreateMultiChooseEffect3(c,nil,cm.cost,
		aux.Stringid(m,1),cm.target1,cm.operation1,
		aux.Stringid(m,2),nil,cm.operation2,
```
