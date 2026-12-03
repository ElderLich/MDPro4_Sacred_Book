# RushDuel.OnlySpecialSummonByEffect

Alias: `RD.OnlySpecialSummonByEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.OnlySpecialSummonByEffect(card, filter)
```

## Description

Registers and returns a Special Summon condition requiring a summoning effect. The filter receives the restriction effect, summoning effect, summoning player, and Summon type.

### Upstream source comment

```text
创建效果: 这张卡不用某个效果不能特殊召唤
```


## Source

[`Rush/Utilities/RDBase.lua:103`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDBase.lua#L103)

```lua
function RushDuel.OnlySpecialSummonByEffect(card, filter)
    local e1 = Effect.CreateEffect(card)
    e1:SetType(EFFECT_TYPE_SINGLE)
    e1:SetCode(EFFECT_SPSUMMON_CONDITION)
    e1:SetProperty(EFFECT_FLAG_CANNOT_DISABLE + EFFECT_FLAG_UNCOPYABLE)
    e1:SetValue(function (e, se, sp, st)
        return se and filter(e, se, sp, st)
    end)
    card:RegisterEffect(e1)
    return e1
end
```
