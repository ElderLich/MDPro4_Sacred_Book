# RushDuel.UnionTarget

Alias: `RD.UnionTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.UnionTarget(target)
```

## Description

Builds the activation check for an open Spell &amp; Trap Zone and a matching monster you control other than the handler. Announces an equip at activation and leaves monster selection to resolution.


## Source

[`Rush/Utilities/RDUnion.lua:39`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDUnion.lua#L39)

```lua
function RushDuel.UnionTarget(target)
    return function(e, tp, eg, ep, ev, re, r, rp, chk)
        if chk == 0 then
            return Duel.GetLocationCount(tp,LOCATION_SZONE)>0 and Duel.IsExistingMatchingCard(target, tp, LOCATION_MZONE, 0, 1, e:GetHandler(), e)
        end
        Duel.SetOperationInfo(0, CATEGORY_EQUIP, e:GetHandler(), 1, 0, 0)
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.RegisterUnionEffect`](/rush/api/functions/RushDuel/RegisterUnionEffect).

```lua
e1:SetTarget(RushDuel.UnionTarget(filter))
```

[Read the call in RDUnion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDUnion.lua#L21)
