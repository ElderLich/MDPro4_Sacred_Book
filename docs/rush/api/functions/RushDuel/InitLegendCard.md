# RushDuel.InitLegendCard

Alias: `RD.InitLegendCard`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.InitLegendCard(c)
```

## Description

Registers an uncopiable Legend marker on c that remains available while Set. Its value is c's original rule code.


## Source

[`Rush/Utilities/RDLegend.lua:15`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLegend.lua#L15)

```lua
function RushDuel.InitLegendCard(c)
    local e1 = Effect.CreateEffect(c)
    e1:SetType(EFFECT_TYPE_SINGLE)
    e1:SetCode(EFFECT_LEGEND_CARD)
    e1:SetProperty(EFFECT_FLAG_CANNOT_DISABLE + EFFECT_FLAG_UNCOPYABLE + EFFECT_FLAG_SET_AVAILABLE)
    e1:SetRange(0xff)
    e1:SetValue(c:GetOriginalCodeRule())
    c:RegisterEffect(e1, true)
end
```

## Used By

The Rush card-script index contains no direct reference to `RushDuel.InitLegendCard`.
