# RushDuel.IsCanBeUnionFusionMaterial2

Alias: `RD.IsCanBeUnionFusionMaterial2`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanBeUnionFusionMaterial2(card, code1, code2)
```

## Description

Returns true if one Union Fusion Material effect has code1 and code2 as its two labels, in either order. Both names must belong to the same effect.

### Upstream source comment

```text
条件: 是否可以作为2只不同卡名的融合术素材
```


## Source

[`Rush/Utilities/RDCondition.lua:177`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L177)

```lua
function RushDuel.IsCanBeUnionFusionMaterial2(card, code1, code2)
    local effects = {card:IsHasEffect(EFFECT_UNION_FUSION_MATERIAL)}
    for i, effect in ipairs(effects) do
        local c1, c2 = effect:GetLabel()
        if (c1 == code1 and c2 == code2) or (c1 == code2 and c2 == code1) then
            return true
        end
    end
    return false
end
```
