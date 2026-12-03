# RushDuel.MaximumMonster

Alias: `RD.MaximumMonster`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.MaximumMonster(e, c)
```

## Description

Returns true when the card has EFFECT_MAXIMUM_MODE and at least one attached material. The global position rules use this predicate.


## Source

[`Rush/Utilities/RDMaximum.lua:29`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDMaximum.lua#L29)

```lua
function RushDuel.MaximumMonster(e, c)
    return c:IsHasEffect(EFFECT_MAXIMUM_MODE) and c:GetOverlayCount() > 0
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.InitMaximum`](/rush/api/functions/RushDuel/InitMaximum).

```lua
e1:SetTarget(RushDuel.MaximumMonster)
```

[Read the call in RDMaximum.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDMaximum.lua#L14)

Also used by [`RushDuel.MaximumMonsterAtk`](/rush/api/functions/RushDuel/MaximumMonsterAtk).
