# RushDuel.FieldToGraveSpecialSummonTarget

Alias: `RD.FieldToGraveSpecialSummonTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FieldToGraveSpecialSummonTarget(any filter, any count, any location) -> any
```

## Description

Rush Duel helper declared in `RDSummon.lua`. Its argument names are extracted from the pinned source; parameter and return types have not yet been reviewed.

## Parameters

- `filter` `any`: Type and behavior are not yet reviewed; see the source.
- `count` `any`: Type and behavior are not yet reviewed; see the source.
- `location` `any`: Type and behavior are not yet reviewed; see the source.

## Returns

- `any`: Return contract has not been reviewed; inspect the source below.

## Source

`Rush/Utilities/RDSummon.lua:502`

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

Generated from the local `Rush/Scripts/` folder and `rush_cards.cdb`.

No indexed local card script currently calls this function.

This can mean the function is unused in the current script set, is only called through an alias, or is available for future/manual scripts.
