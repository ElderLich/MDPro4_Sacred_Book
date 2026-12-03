# RushDuel.HandToGraveSpecialSummonTarget

Alias: `RD.HandToGraveSpecialSummonTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.HandToGraveSpecialSummonTarget(filter, count)
```

## Description

Builds a cancelable selection of exactly count matching hand cards other than the monster being summoned. Keeps the Group alive on the effect for the operation and returns whether the selection succeeded.


## Source

[`Rush/Utilities/RDSummon.lua:465`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L465)

```lua
function RushDuel.HandToGraveSpecialSummonTarget(filter, count)
    return function(e, tp, eg, ep, ev, re, r, rp, chk, c)
        local mg = Duel.GetMatchingGroup(filter, tp, LOCATION_HAND, 0, c, e, tp)
        local sg = RushDuel.Select(HINTMSG_TOGRAVE, tp, mg, nil, true, count, count)
        if sg and sg:GetCount() == count then
            sg:KeepAlive()
            e:SetLabelObject(sg)
            return true
        else
            return false
        end
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddHandToGraveSpecialSummonProcedure`](/rush/api/functions/RushDuel/AddHandToGraveSpecialSummonProcedure).

```lua
local tg = RushDuel.HandToGraveSpecialSummonTarget(filter, count)
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L450)
