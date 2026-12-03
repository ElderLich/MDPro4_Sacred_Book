# RushDuel.CreateMultiChooseEffectSpell

Alias: `RD.CreateMultiChooseEffectSpell`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateMultiChooseEffectSpell(any card, any condition, any cost, any hint1, any target1, any operation1, any hint2, any target2, any operation2) -> any
```

## Description

Rush Duel helper declared in `RDBase.lua`. Its argument names are extracted from the pinned source; parameter and return types have not yet been reviewed.

### Upstream source comment

```text
创建效果: 选择效果 (魔法)
```

## Parameters

- `card` `any`: Type and behavior are not yet reviewed; see the source.
- `condition` `any`: Type and behavior are not yet reviewed; see the source.
- `cost` `any`: Type and behavior are not yet reviewed; see the source.
- `hint1` `any`: Type and behavior are not yet reviewed; see the source.
- `target1` `any`: Type and behavior are not yet reviewed; see the source.
- `operation1` `any`: Type and behavior are not yet reviewed; see the source.
- `hint2` `any`: Type and behavior are not yet reviewed; see the source.
- `target2` `any`: Type and behavior are not yet reviewed; see the source.
- `operation2` `any`: Type and behavior are not yet reviewed; see the source.

## Returns

- `any`: Return contract has not been reviewed; inspect the source below.

## Source

`Rush/Utilities/RDBase.lua:244`

```lua
function RushDuel.CreateMultiChooseEffectSpell(card, condition, cost, hint1, target1, operation1, hint2, target2, operation2)
    local e1 = Effect.CreateEffect(card)
    e1:SetType(EFFECT_TYPE_ACTIVATE)
	e1:SetCode(EVENT_FREE_CHAIN)
    if condition ~= nil then
        e1:SetCondition(condition)
    end
    if cost ~= nil then
        e1:SetCost(cost)
    end
    local e2 = e1:Clone()
    e1:SetDescription(hint1)
    e2:SetDescription(hint2)
    e1:SetTarget(RushDuel.MultiChooseEffectTarget(target1))
    e2:SetTarget(RushDuel.MultiChooseEffectTarget(target2))
    e1:SetOperation(operation1)
    e2:SetOperation(operation2)
    card:RegisterEffect(e1)
    card:RegisterEffect(e2)
    return e1, e2
end
```

## Used By

Generated from the local `Rush/Scripts/` folder and `rush_cards.cdb`.

- Detected in **1** indexed script(s).
- Search this function in the [Script Explorer](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CreateMultiChooseEffectSpell) with `RushDuel.CreateMultiChooseEffectSpell`.

| Card | ID | Script | Detected Calls |
| --- | ---: | --- | ---: |
| Card 120109070 | `120109070` | [Rush/Scripts/c120109070.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120109070.lua) | 1 |

## Script Examples

### Card 120109070 (`120109070`)

Source: [Rush/Scripts/c120109070.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120109070.lua)

```lua
	RD.AddCodeList(c,list)
	--Activate
	local e1,e2=RD.CreateMultiChooseEffectSpell(c,cm.condition,nil,aux.Stringid(m,1),cm.target1,cm.activate1,aux.Stringid(m,2),cm.target2,cm.activate2)
	e1:SetCategory(CATEGORY_POSITION)
	e2:SetCategory(CATEGORY_TOGRAVE+CATEGORY_CONTROL)
```
