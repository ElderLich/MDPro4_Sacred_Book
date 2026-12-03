# RushDuel.IsCanBeUnionFusionMaterial

Alias: `RD.IsCanBeUnionFusionMaterial`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanBeUnionFusionMaterial(card, code)
```

## Description

Checks the two passcodes stored as labels on each EFFECT_UNION_FUSION_MATERIAL effect. Returns true if either label matches code.

### Upstream source comment

```text
条件: 是否可以作为2只不同卡名的融合术素材
```


## Source

[`Rush/Utilities/RDCondition.lua:166`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L166)

```lua
function RushDuel.IsCanBeUnionFusionMaterial(card, code)
    local effects = {card:IsHasEffect(EFFECT_UNION_FUSION_MATERIAL)}
    for i, effect in ipairs(effects) do
        local code1, code2 = effect:GetLabel()
        if code1 == code or code2 == code then
            return true
        end
    end
    return false
end
```
