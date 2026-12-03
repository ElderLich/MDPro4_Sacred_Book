# RushDuel.EquipOperation

Alias: `RD.EquipOperation`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.EquipOperation(target)
```

## Description

Builds the resolution callback. The player selects one matching monster on either field with the filter's last argument set to true. If the Equip Card is still related to its effect, equips it to that monster.


## Source

[`Rush/Utilities/RDEquip.lua:40`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDEquip.lua#L40)

```lua
function RushDuel.EquipOperation(target)
    return function(e, tp, eg, ep, ev, re, r, rp)
        local c = e:GetHandler()
        Duel.Hint(HINT_SELECTMSG, tp, HINTMSG_EQUIP)
        local g = Duel.SelectMatchingCard(tp, target, tp, LOCATION_MZONE, LOCATION_MZONE, 1, 1, nil, e, tp, true)
        local tc = g:GetFirst()
        if tc and c:IsRelateToEffect(e) then
            Duel.HintSelection(g)
            Duel.Equip(tp, c, tc)
        end
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.RegisterEquipEffect`](/rush/api/functions/RushDuel/RegisterEquipEffect).

```lua
e1:SetOperation(RushDuel.EquipOperation(target))
```

[Read the call in RDEquip.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDEquip.lua#L21)
