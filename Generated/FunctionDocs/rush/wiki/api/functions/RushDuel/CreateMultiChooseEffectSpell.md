# RushDuel.CreateMultiChooseEffectSpell

Alias: `RD.CreateMultiChooseEffectSpell`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateMultiChooseEffectSpell(card, condition, cost, hint1, target1, operation1, hint2, target2, operation2)
```

## Description

Registers and returns two Spell activation effects using EVENT_FREE_CHAIN, a shared condition and cost, and separate descriptions, targets, and operations.

### Upstream source comment

```text
创建效果: 选择效果 (魔法)
```


## Source

[`Rush/Utilities/RDBase.lua:244`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDBase.lua#L244)

::: details Read the full Lua implementation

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

:::
