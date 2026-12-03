# RushDuel.IsCanAttachCannotToHandEffect

Alias: `RD.IsCanAttachCannotToHandEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanAttachCannotToHandEffect(card, value)
```

## Description

Rejects a new grant if a labeled EFFECT_CANNOT_TO_HAND_EFFECT already has the blanket value 1. Existing callback protections and the proposed value are not evaluated here.

### Upstream source comment

```text
条件: 可否赋予效果 - 不会因效果回到手卡
```


## Source

[`Rush/Utilities/RDCondition.lua:325`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L325)

```lua
function RushDuel.IsCanAttachCannotToHandEffect(card, value)
    local values = RushDuel.GetEffectValues(card, EFFECT_CANNOT_TO_HAND_EFFECT)
    for _, val in ipairs(values) do
        if val == 1 then
            return false
        end
    end
    return true
end
```
