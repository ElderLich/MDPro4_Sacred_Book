# RushDuel.EnableFakeLegend

Alias: `RD.EnableFakeLegend`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.EnableFakeLegend(card, location)
```

## Description

Registers and returns a Legend marker with value zero in the specified locations. The marker remains available while Set and lets IsLegendCard recognize the card there.

### Upstream source comment

```text
当作传说卡 (赝品)
```


## Source

[`Rush/Utilities/RDLegend.lua:63`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLegend.lua#L63)

```lua
function RushDuel.EnableFakeLegend(card, location)
    local e1 = Effect.CreateEffect(card)
    e1:SetType(EFFECT_TYPE_SINGLE)
    e1:SetCode(EFFECT_LEGEND_CARD)
    e1:SetProperty(EFFECT_FLAG_CANNOT_DISABLE + EFFECT_FLAG_UNCOPYABLE + EFFECT_FLAG_SET_AVAILABLE + EFFECT_FLAG_SINGLE_RANGE)
    e1:SetRange(location)
    e1:SetValue(0)
    card:RegisterEffect(e1, true)
    return e1
end
```
