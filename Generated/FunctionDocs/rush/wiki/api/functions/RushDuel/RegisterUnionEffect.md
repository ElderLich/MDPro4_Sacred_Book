# RushDuel.RegisterUnionEffect

Alias: `RD.RegisterUnionEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RegisterUnionEffect(card, target, condition, cost, operation, limit)
```

## Description

Registers and returns the monster's ignition effect for equipping itself to another face-up monster you control. Also registers its equip limit and stores the eligibility predicate so other effects can check the same pairing.

### Upstream source comment

```text
注册效果: 同盟怪兽的同盟效果
```


## Source

[`Rush/Utilities/RDUnion.lua:5`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDUnion.lua#L5)

::: details Read the full Lua implementation

```lua
function RushDuel.RegisterUnionEffect(card, target, condition, cost, operation, limit)
    local filter = function(c, e, re)
        return c:IsFaceup() and target(c, e, re)
    end
    -- Union
    local e1 = Effect.CreateEffect(card)
    e1:SetDescription(1060)
    e1:SetCategory(CATEGORY_EQUIP)
    e1:SetType(EFFECT_TYPE_IGNITION)
    e1:SetRange(LOCATION_MZONE)
    if condition then
        e1:SetCondition(condition)
    end
    if cost then
        e1:SetCost(cost)
    end
    e1:SetTarget(RushDuel.UnionTarget(filter))
    e1:SetOperation(RushDuel.UnionOperation(filter, operation, limit))
    card:RegisterEffect(e1)
    -- Equip Limit
    local e2 = Effect.CreateEffect(card)
    e2:SetType(EFFECT_TYPE_SINGLE)
    e2:SetCode(EFFECT_EQUIP_LIMIT)
    e2:SetProperty(EFFECT_FLAG_CANNOT_DISABLE)
    e2:SetValue(RushDuel.UnionFilter(filter))
    card:RegisterEffect(e2)
    local e3 = Effect.CreateEffect(card)
    e3:SetType(EFFECT_TYPE_SINGLE)
    e3:SetCode(EFFECT_UNION_TARGET)
    e3:SetProperty(EFFECT_FLAG_CANNOT_DISABLE)
    e3:SetValue(filter)
    card:RegisterEffect(e3)
    return e1
end
```

:::
