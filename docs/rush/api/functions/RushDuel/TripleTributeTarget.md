# RushDuel.TripleTributeTarget

Alias: `RD.TripleTributeTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.TripleTributeTarget(value)
```

## Description

Builds the predicate that requires both value(e, candidate) and the candidate's is_can_triple_tribute marker before offering this procedure.


## Source

[`Rush/Utilities/RDSummon.lua:350`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L350)

```lua
function RushDuel.TripleTributeTarget(value)
    return function(e, c)
        return value(e, c) and c.is_can_triple_tribute
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.CreateTripleTribute`](/rush/api/functions/RushDuel/CreateTripleTribute).

```lua
e1:SetTarget(RushDuel.TripleTributeTarget(value))
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L335)
