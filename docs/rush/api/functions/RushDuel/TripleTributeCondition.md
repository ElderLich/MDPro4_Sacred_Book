# RushDuel.TripleTributeCondition

Alias: `RD.TripleTributeCondition`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.TripleTributeCondition(e, c, minc)
```

## Description

Checks that the procedure's handler belongs to the monster's legal Tribute group, that its release leaves an available Monster Zone and that the required minimum is at most three.


## Source

[`Rush/Utilities/RDSummon.lua:341`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L341)

```lua
function RushDuel.TripleTributeCondition(e, c, minc)
    if c == nil then
        return true
    end
    local tc = e:GetHandler()
    local tp = c:GetControler()
    local mg = Duel.GetTributeGroup(c)
    return minc <= 3 and mg:IsContains(tc) and Duel.GetMZoneCount(tp, tc) > 0
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.CreateTripleTribute`](/rush/api/functions/RushDuel/CreateTripleTribute).

```lua
e1:SetCondition(RushDuel.TripleTributeCondition)
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L334)
