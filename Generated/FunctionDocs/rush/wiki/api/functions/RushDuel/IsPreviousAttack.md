# RushDuel.IsPreviousAttack

Alias: `RD.IsPreviousAttack`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPreviousAttack(card, atk)
```

## Description

Tests whether the card's previous on-field ATK equals atk.

### Upstream source comment

```text
条件: 位置变化前的攻击力
```


## Source

[`Rush/Utilities/RDCondition.lua:226`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L226)

```lua
function RushDuel.IsPreviousAttack(card, atk)
    return card:GetPreviousAttackOnField() == atk
end
```
