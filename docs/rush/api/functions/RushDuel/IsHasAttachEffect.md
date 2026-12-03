# RushDuel.IsHasAttachEffect

Alias: `RD.IsHasAttachEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsHasAttachEffect(card, code)
```

## Description

Returns true if RD.GetAttachEffects finds an effect with the supplied code and the FLAG_ATTACH_EFFECT label on the card.

### Upstream source comment

```text
条件: 被赋予了效果
```


## Source

[`Rush/Utilities/RDCondition.lua:239`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L239)

```lua
function RushDuel.IsHasAttachEffect(card, code)
    return #RushDuel.GetAttachEffects(card, code) ~= 0
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.IsCanAttachDirectAttack`](/rush/api/functions/RushDuel/IsCanAttachDirectAttack).

```lua
return RushDuel.IsCanAttack(card) and not card:IsHasEffect(EFFECT_CANNOT_DIRECT_ATTACK) and not RushDuel.IsHasAttachEffect(card, EFFECT_DIRECT_ATTACK)
```

[Read the call in RDCondition.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L244)

Also used by [`RushDuel.IsCanAttachPierce`](/rush/api/functions/RushDuel/IsCanAttachPierce), [`RushDuel.IsCanAttachAttackAll`](/rush/api/functions/RushDuel/IsCanAttachAttackAll), [`RushDuel.IsCanAttachAttackNotChainTrap`](/rush/api/functions/RushDuel/IsCanAttachAttackNotChainTrap).
