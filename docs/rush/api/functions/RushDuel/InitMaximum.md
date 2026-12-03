# RushDuel.InitMaximum

Alias: `RD.InitMaximum`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.InitMaximum()
```

## Description

Installs field rules for both players that keep monsters in Maximum Mode in face-up Attack Position and prevent them from being Set.

### Upstream source comment

```text
初始化极大怪兽规则
```


## Source

[`Rush/Utilities/RDMaximum.lua:8`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDMaximum.lua#L8)

::: details Read the full Lua implementation

```lua
function RushDuel.InitMaximum()
    -- 不可改变表示形式
    local e1 = Effect.GlobalEffect()
    e1:SetType(EFFECT_TYPE_FIELD)
    e1:SetCode(EFFECT_SET_POSITION)
    e1:SetTargetRange(LOCATION_MZONE, LOCATION_MZONE)
    e1:SetTarget(RushDuel.MaximumMonster)
    e1:SetValue(POS_FACEUP_ATTACK)
    Duel.RegisterEffect(e1, 0)
    local e2 = e1:Clone()
    e2:SetCode(EFFECT_CANNOT_CHANGE_POSITION)
    e2:SetValue(0)
    Duel.RegisterEffect(e2, 0)
    local e3 = e2:Clone()
    e3:SetCode(EFFECT_CANNOT_CHANGE_POS_E)
    e3:SetTarget(RushDuel.MaximumMonsterAtk)
    Duel.RegisterEffect(e3, 0)
    local e4 = e2:Clone()
    e4:SetCode(EFFECT_CANNOT_TURN_SET)
    Duel.RegisterEffect(e4, 0)
end
```

:::

## Used By

The Rush library uses this helper inside [`RushDuel.InitRule`](/rush/api/functions/RushDuel/InitRule).

```lua
RushDuel.InitMaximum()
```

[Read the call in RDRule.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRule.lua#L96)
