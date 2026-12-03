# RushDuel.DecreaseSummonValue

Alias: `RD.DecreaseSummonValue`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.DecreaseSummonValue(value)
```

## Description

Builds the value callback for EFFECT_DECREASE_TRIBUTE. Whenever called, it returns the supplied reduction value followed by 1.


## Source

[`Rush/Utilities/RDSummon.lua:375`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L375)

```lua
function RushDuel.DecreaseSummonValue(value)
    return function(e, c)
        return value, 1
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.DecreaseSummonTribute`](/rush/api/functions/RushDuel/DecreaseSummonTribute).

```lua
e1:SetValue(RushDuel.DecreaseSummonValue(value or 0x1))
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L371)
