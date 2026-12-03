# RushDuel.IsCanAttachExtraAttack

Alias: `RD.IsCanAttachExtraAttack`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanAttachExtraAttack(card, value)
```

## Description

Checks the card's attack ban and existing Rush extra-attack values. A proposed numeric value must exceed each existing labeled EFFECT_EXTRA_ATTACK value.

### Upstream source comment

```text
条件: 可否赋予效果 - 多次攻击
```


## Source

[`Rush/Utilities/RDCondition.lua:251`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L251)

```lua
function RushDuel.IsCanAttachExtraAttack(card, value)
    if not RushDuel.IsCanAttack(card) then
        return false
    end
    local values = RushDuel.GetEffectValues(card, EFFECT_EXTRA_ATTACK)
    for _, val in ipairs(values) do
        if val >= value then
            return false
        end
    end
    return true
end
```
