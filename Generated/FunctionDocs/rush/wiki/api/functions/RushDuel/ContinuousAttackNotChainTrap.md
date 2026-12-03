# RushDuel.ContinuousAttackNotChainTrap

Alias: `RD.ContinuousAttackNotChainTrap`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ContinuousAttackNotChainTrap(card)
```

## Description

Registers and returns an attack-declaration listener on card. When this card attacks, the opponent cannot activate a Trap Card in that response chain.

### Upstream source comment

```text
永续效果: 攻击宣言时, 对方不能把陷阱卡发动
```


## Source

[`Rush/Utilities/RDContinuous.lua:67`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDContinuous.lua#L67)

```lua
function RushDuel.ContinuousAttackNotChainTrap(card)
    local e1 = Effect.CreateEffect(card)
    e1:SetType(EFFECT_TYPE_SINGLE + EFFECT_TYPE_CONTINUOUS)
    e1:SetCode(EVENT_ATTACK_ANNOUNCE)
    e1:SetLabel(card:GetOriginalCode())
    e1:SetOperation(RushDuel.AttackNotChainTrapOperation)
    card:RegisterEffect(e1)
    return e1
end
```
