# RushDuel.IsCanBeDoubleFusionMaterial

Alias: `RD.IsCanBeDoubleFusionMaterial`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanBeDoubleFusionMaterial(card, code)
```

## Description

Looks for EFFECT_DOUBLE_FUSION_MATERIAL with value equal to code. On the first match it returns the optional target callback's result for this card, or true if there is no callback.

### Upstream source comment

```text
条件: 是否可以作为2只数量的融合术素材
```


## Source

[`Rush/Utilities/RDCondition.lua:151`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L151)

```lua
function RushDuel.IsCanBeDoubleFusionMaterial(card, code)
    local effects = {card:IsHasEffect(EFFECT_DOUBLE_FUSION_MATERIAL)}
    for i, effect in ipairs(effects) do
        local value = effect:GetValue()
        if value == code then
            local target = effect:GetTarget()
            if target then
                return target(effect, card)
            end
            return true
        end
    end
    return false
end
```
