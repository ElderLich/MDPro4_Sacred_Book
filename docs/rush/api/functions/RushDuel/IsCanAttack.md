# RushDuel.IsCanAttack

Alias: `RD.IsCanAttack`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanAttack(card)
```

## Description

Tests for the absence of EFFECT_CANNOT_ATTACK on the card. Other attack-declaration requirements, including valid targets, are outside this marker check.

### Upstream source comment

```text
条件: 可以攻击
```


## Source

[`Rush/Utilities/RDCondition.lua:235`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L235)

```lua
function RushDuel.IsCanAttack(card)
    return not card:IsHasEffect(EFFECT_CANNOT_ATTACK)
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.IsCanAttachDirectAttack`](/rush/api/functions/RushDuel/IsCanAttachDirectAttack).

```lua
return RushDuel.IsCanAttack(card) and not card:IsHasEffect(EFFECT_CANNOT_DIRECT_ATTACK) and not RushDuel.IsHasAttachEffect(card, EFFECT_DIRECT_ATTACK)
```

[Read the call in RDCondition.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L244)

Also used by [`RushDuel.IsCanAttachPierce`](/rush/api/functions/RushDuel/IsCanAttachPierce), [`RushDuel.IsCanAttachExtraAttack`](/rush/api/functions/RushDuel/IsCanAttachExtraAttack), [`RushDuel.IsCanAttachExtraAttackMonster`](/rush/api/functions/RushDuel/IsCanAttachExtraAttackMonster), [`RushDuel.IsCanAttachAttackAll`](/rush/api/functions/RushDuel/IsCanAttachAttackAll), [`RushDuel.IsCanAttachAttackNotChainTrap`](/rush/api/functions/RushDuel/IsCanAttachAttackNotChainTrap).
