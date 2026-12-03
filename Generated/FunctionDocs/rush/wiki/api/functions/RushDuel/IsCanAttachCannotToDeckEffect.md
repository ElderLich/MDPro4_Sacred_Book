# RushDuel.IsCanAttachCannotToDeckEffect

Alias: `RD.IsCanAttachCannotToDeckEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanAttachCannotToDeckEffect(card, value)
```

## Description

Returns false if a labeled EFFECT_CANNOT_TO_DECK_EFFECT already has the blanket value 1. The check does not compare the proposed value with individual callback protections.

### Upstream source comment

```text
条件: 可否赋予效果 - 不会因效果回到手卡
```


## Source

[`Rush/Utilities/RDCondition.lua:335`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L335)

```lua
function RushDuel.IsCanAttachCannotToDeckEffect(card, value)
    local values = RushDuel.GetEffectValues(card, EFFECT_CANNOT_TO_DECK_EFFECT)
    for _, val in ipairs(values) do
        if val == 1 then
            return false
        end
    end
    return true
end
```
