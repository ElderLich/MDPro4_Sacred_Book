# RushDuel.MaximumSummonCheck

Alias: `RD.MaximumSummonCheck`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.MaximumSummonCheck(g)
```

## Description

Returns true when every selected piece has a different card code. The procedure selects two from a pool containing only its left and right codes.


## Source

[`Rush/Utilities/RDMaximum.lua:89`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDMaximum.lua#L89)

```lua
function RushDuel.MaximumSummonCheck(g)
    return g:GetClassCount(Card.GetCode) == #g
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.MaximumSummonCondition`](/rush/api/functions/RushDuel/MaximumSummonCondition).

```lua
return Duel.GetMZoneCount(tp, fg) > 0 and mg:CheckSubGroup(RushDuel.MaximumSummonCheck, 2, 2)
```

[Read the call in RDMaximum.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDMaximum.lua#L100)

Also used by [`RushDuel.MaximumSummonTarget`](/rush/api/functions/RushDuel/MaximumSummonTarget).
