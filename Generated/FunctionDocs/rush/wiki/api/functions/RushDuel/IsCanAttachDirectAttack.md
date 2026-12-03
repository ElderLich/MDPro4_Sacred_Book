# RushDuel.IsCanAttachDirectAttack

Alias: `RD.IsCanAttachDirectAttack`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanAttachDirectAttack(card)
```

## Description

Checks that the card has neither an attack ban nor a direct-attack ban and has no Rush-labeled EFFECT_DIRECT_ATTACK grant already.

### Upstream source comment

```text
条件: 可否赋予效果 - 直接攻击
```


## Source

[`Rush/Utilities/RDCondition.lua:243`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L243)

```lua
function RushDuel.IsCanAttachDirectAttack(card)
    return RushDuel.IsCanAttack(card) and not card:IsHasEffect(EFFECT_CANNOT_DIRECT_ATTACK) and not RushDuel.IsHasAttachEffect(card, EFFECT_DIRECT_ATTACK)
end
```
