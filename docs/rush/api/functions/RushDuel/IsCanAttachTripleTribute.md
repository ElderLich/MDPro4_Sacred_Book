# RushDuel.IsCanAttachTripleTribute

Alias: `RD.IsCanAttachTripleTribute`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanAttachTripleTribute(card, value)
```

## Description

Checks the same player restriction and Tribute eligibility as the double-Tribute grant, then compares the proposed value with the card's labeled EFFECT_TRIPLE_TRIBUTE values.

### Upstream source comment

```text
条件: 可否赋予效果 - 三重解放
```


## Source

[`Rush/Utilities/RDCondition.lua:292`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L292)

```lua
function RushDuel.IsCanAttachTripleTribute(card, value)
    if Duel.IsPlayerAffectedByEffect(card:GetControler(), EFFECT_CANNOT_DOUBLE_TRIBUTE) then
        return false
    end
    if card:IsHasEffect(EFFECT_UNRELEASABLE_SUM) then
        return false
    end
    local values = RushDuel.GetEffectValues(card, EFFECT_TRIPLE_TRIBUTE)
    return RushDuel.CheckValueDoubleTribute(values, value)
end
```

## Used By

The Rush card-script index contains no direct reference to `RushDuel.IsCanAttachTripleTribute`.
