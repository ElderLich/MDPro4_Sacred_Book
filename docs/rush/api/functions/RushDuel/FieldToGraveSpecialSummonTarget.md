# RushDuel.FieldToGraveSpecialSummonTarget

Alias: `RD.FieldToGraveSpecialSummonTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FieldToGraveSpecialSummonTarget(filter, count, location)
```

## Description

Builds the cancelable selection of exactly count matching cards in your specified location. Verifies their departure leaves a Monster Zone, keeps the selected Group alive on the effect and returns whether selection succeeded.


## Source

[`Rush/Utilities/RDSummon.lua:502`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L502)

```lua
function RushDuel.FieldToGraveSpecialSummonTarget(filter, count, location)
    return function(e, tp, eg, ep, ev, re, r, rp, chk, c)
        local mg = Duel.GetMatchingGroup(filter, tp, location, 0, nil, e, tp)
        local sg = RushDuel.Select(HINTMSG_TOGRAVE, tp, mg, Auxiliary.mzctcheck, true, count, count, tp)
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

The Rush library uses this helper inside [`RushDuel.AddFieldToGraveSpecialSummonProcedure`](/rush/api/functions/RushDuel/AddFieldToGraveSpecialSummonProcedure).

```lua
local tg = RushDuel.FieldToGraveSpecialSummonTarget(filter, count, location)
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L487)
