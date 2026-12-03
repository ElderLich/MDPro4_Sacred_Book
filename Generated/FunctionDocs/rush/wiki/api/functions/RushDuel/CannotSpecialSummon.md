# RushDuel.CannotSpecialSummon

Alias: `RD.CannotSpecialSummon`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CannotSpecialSummon(card, range)
```

## Description

Registers and returns a Special Summon prohibition on card. Supply range to limit the prohibition to specific locations. The effect cannot be disabled or copied.

### Upstream source comment

```text
创建效果: 这张卡不能特殊召唤
```


## Source

[`Rush/Utilities/RDBase.lua:74`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDBase.lua#L74)

```lua
function RushDuel.CannotSpecialSummon(card, range)
    local e1 = Effect.CreateEffect(card)
    e1:SetType(EFFECT_TYPE_SINGLE)
    e1:SetCode(EFFECT_SPSUMMON_CONDITION)
    if range then
        e1:SetProperty(EFFECT_FLAG_CANNOT_DISABLE + EFFECT_FLAG_UNCOPYABLE + EFFECT_FLAG_SINGLE_RANGE)
        e1:SetRange(range)
    else
        e1:SetProperty(EFFECT_FLAG_CANNOT_DISABLE + EFFECT_FLAG_UNCOPYABLE)
    end
    card:RegisterEffect(e1)
    return e1
end
```
