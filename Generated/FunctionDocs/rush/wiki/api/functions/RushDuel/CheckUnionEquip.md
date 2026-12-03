# RushDuel.CheckUnionEquip

Alias: `RD.CheckUnionEquip`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CheckUnionEquip(e, c, ec)
```

## Description

Returns true if any EFFECT_UNION_TARGET on the proposed Union card ec accepts monster c. Its predicate receives the monster, the registered Union effect and the requesting effect.

### Upstream source comment

```text
检查是否可以同盟装备
```


## Source

[`Rush/Utilities/RDUnion.lua:72`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDUnion.lua#L72)

```lua
function RushDuel.CheckUnionEquip(e, c, ec)
    local effects = {ec:IsHasEffect(EFFECT_UNION_TARGET)}
    for i, effect in ipairs(effects) do
        local value = effect:GetValue()
        if value(c, effect, e) then
            return true
        end
    end
    return false
end
```
