# RushDuel.IsCanAttachAttackAll

Alias: `RD.IsCanAttachAttackAll`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanAttachAttackAll(card, value)
```

## Description

Tests that the monster lacks an attack ban and an existing Rush attack-all grant. The helper accepts value but only checks the presence of the grant.

### Upstream source comment

```text
条件: 可否赋予效果 - 全体攻击
```


## Source

[`Rush/Utilities/RDCondition.lua:277`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L277)

```lua
function RushDuel.IsCanAttachAttackAll(card, value)
    return RushDuel.IsCanAttack(card) and not RushDuel.IsHasAttachEffect(card, EFFECT_ATTACK_ALL)
end
```

## Used By

The Rush card-script index contains no direct reference to `RushDuel.IsCanAttachAttackAll`.
