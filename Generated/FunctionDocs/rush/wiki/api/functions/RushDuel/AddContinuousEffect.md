# RushDuel.AddContinuousEffect

Alias: `RD.AddContinuousEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AddContinuousEffect(Card c, ... Effect) -> void
```

## Description

Records effects on the card's Lua metatable so Rush scripts can recognize a monster with a Continuous Effect. Register each engine effect separately, or pass an effect returned by a helper that registered it. The recorder skips copied effects.

## Parameters

- `c` `Card` — Card whose script declares the effects.
- `...` `Effect` — One or more Effect objects to record in declaration order.

## Returns

No return values.

## Example

```lua
-- Botanical Lion (c120109052.lua) registers its ATK and control effects,
-- then records both for Rush card filters.
RD.AddContinuousEffect(c,e1,e2)
```

## Source

[`Rush/Utilities/RDContinuous.lua:5`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDContinuous.lua#L5)

```lua
function RushDuel.AddContinuousEffect(c, ...)
    if c:IsStatus(STATUS_COPYING_EFFECT) then
        return
    end
    if c.continuous_effect == nil then
        local mt = getmetatable(c)
        mt.continuous_effect = {...}
    else
        for _, e in ipairs {...} do
            table.insert(c.continuous_effect, e)
        end
    end
end
```
