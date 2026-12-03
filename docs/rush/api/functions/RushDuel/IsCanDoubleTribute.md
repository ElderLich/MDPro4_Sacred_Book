# RushDuel.IsCanDoubleTribute

Alias: `RD.IsCanDoubleTribute`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanDoubleTribute(card, target)
```

## Description

Tests the card's EFFECT_DOUBLE_TRIBUTE effects against the monster to be Summoned. Value 1 qualifies unconditionally, otherwise the value callback receives the effect and target monster.

### Upstream source comment

```text
条件: 是否可以使用双重解放
```


## Source

[`Rush/Utilities/RDCondition.lua:384`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L384)

```lua
function RushDuel.IsCanDoubleTribute(card, target)
    local effects = {card:IsHasEffect(EFFECT_DOUBLE_TRIBUTE)}
    for i, effect in ipairs(effects) do
        local value = effect:GetValue()
        if value == 1 then
            return true
        elseif value(effect, target) then
            return true
        end
    end
    return false
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.SplitTribute`](/rush/api/functions/RushDuel/SplitTribute).

```lua
if RushDuel.IsCanDoubleTribute(tc, card) then
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L237)
