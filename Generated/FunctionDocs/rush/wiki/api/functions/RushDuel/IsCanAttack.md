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
