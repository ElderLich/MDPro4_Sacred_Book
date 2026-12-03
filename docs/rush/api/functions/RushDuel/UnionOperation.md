# RushDuel.UnionOperation

Alias: `RD.UnionOperation`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.UnionOperation(target, operation, limit)
```

## Description

Builds the resolution callback. Selects another eligible monster you control, attempts to equip the handler while it is related to the effect, then passes that monster to the optional operation. The optional limit runs afterward even if no monster was selected.


## Source

[`Rush/Utilities/RDUnion.lua:47`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDUnion.lua#L47)

::: details Read the full Lua implementation

```lua
function RushDuel.UnionOperation(target, operation, limit)
    return function(e, tp, eg, ep, ev, re, r, rp)
        local c = e:GetHandler()
        Duel.Hint(HINT_SELECTMSG, tp, HINTMSG_EQUIP)
        local g = Duel.SelectMatchingCard(tp, target, tp, LOCATION_MZONE, 0, 1, 1, c, e)
        local tc = g:GetFirst()
        if tc and c:IsRelateToEffect(e) then
            Duel.HintSelection(g)
            RushDuel.UnionEquip(tp, tc, c)
            if operation then
                operation(e, tp, eg, ep, ev, re, r, rp, tc)
            end
        end
        if limit then
            limit(e, tp, eg, ep, ev, re, r, rp)
        end
    end
end
```

:::

## Used By

The Rush library uses this helper inside [`RushDuel.RegisterUnionEffect`](/rush/api/functions/RushDuel/RegisterUnionEffect).

```lua
e1:SetOperation(RushDuel.UnionOperation(filter, operation, limit))
```

[Read the call in RDUnion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDUnion.lua#L22)
