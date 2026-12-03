# RushDuel.IsCanAttachDoubleTribute

Alias: `RD.IsCanAttachDoubleTribute`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanAttachDoubleTribute(card, value)
```

## Description

Rejects a monster that cannot be Tributed for a Summon or whose controller has EFFECT_CANNOT_DOUBLE_TRIBUTE. It then compares the proposed value with existing labeled double-Tribute grants for duplicate coverage.

### Upstream source comment

```text
条件: 可否赋予效果 - 双重解放
```


## Source

[`Rush/Utilities/RDCondition.lua:281`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L281)

```lua
function RushDuel.IsCanAttachDoubleTribute(card, value)
    if Duel.IsPlayerAffectedByEffect(card:GetControler(), EFFECT_CANNOT_DOUBLE_TRIBUTE) then
        return false
    end
    if card:IsHasEffect(EFFECT_UNRELEASABLE_SUM) then
        return false
    end
    local values = RushDuel.GetEffectValues(card, EFFECT_DOUBLE_TRIBUTE)
    return RushDuel.CheckValueDoubleTribute(values, value)
end
```
