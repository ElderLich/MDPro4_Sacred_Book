# RushDuel.IsCanAttachPierce

Alias: `RD.IsCanAttachPierce`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanAttachPierce(card)
```

## Description

Accepts a monster without EFFECT_CANNOT_ATTACK that has no existing FLAG_ATTACH_EFFECT grant for EFFECT_PIERCE.

### Upstream source comment

```text
条件: 可否赋予效果 - 贯通
```


## Source

[`Rush/Utilities/RDCondition.lua:247`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L247)

```lua
function RushDuel.IsCanAttachPierce(card)
    return RushDuel.IsCanAttack(card) and not RushDuel.IsHasAttachEffect(card, EFFECT_PIERCE)
end
```
