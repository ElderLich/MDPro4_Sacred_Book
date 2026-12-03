# RushDuel.HandConfirmSpecialSummonTarget

Alias: `RD.HandConfirmSpecialSummonTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.HandConfirmSpecialSummonTarget(filter)
```

## Description

Builds a cancelable choice of one matching hand card to reveal. Stores that Card on the effect and returns true for a selection or false on cancellation.


## Source

[`Rush/Utilities/RDSummon.lua:428`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L428)

```lua
function RushDuel.HandConfirmSpecialSummonTarget(filter)
    return function(e, tp, eg, ep, ev, re, r, rp, chk, c)
        local mg = Duel.GetMatchingGroup(filter, tp, LOCATION_HAND, 0, nil, e, tp, c)
        Duel.Hint(HINT_SELECTMSG, tp, HINTMSG_CONFIRM)
        local tc = mg:SelectUnselect(nil, tp, false, true, 1, 1)
        if tc then
            e:SetLabelObject(tc)
            return true
        else
            return false
        end
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddHandConfirmSpecialSummonProcedure`](/rush/api/functions/RushDuel/AddHandConfirmSpecialSummonProcedure).

```lua
local tg = RushDuel.HandConfirmSpecialSummonTarget(filter)
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L413)
