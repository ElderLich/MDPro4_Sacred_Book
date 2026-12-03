# RushDuel.EquipTarget

Alias: `RD.EquipTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.EquipTarget(target)
```

## Description

Builds the activation callback. With chk equal to zero it checks either Monster Zone using target(c, e, tp, true). At activation it announces the equip and leaves selection to resolution.


## Source

[`Rush/Utilities/RDEquip.lua:32`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDEquip.lua#L32)

```lua
function RushDuel.EquipTarget(target)
    return function(e, tp, eg, ep, ev, re, r, rp, chk)
        if chk == 0 then
            return Duel.IsExistingMatchingCard(target, tp, LOCATION_MZONE, LOCATION_MZONE, 1, nil, e, tp, true)
        end
        Duel.SetOperationInfo(0, CATEGORY_EQUIP, e:GetHandler(), 1, 0, 0)
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.RegisterEquipEffect`](/rush/api/functions/RushDuel/RegisterEquipEffect).

```lua
e1:SetTarget(RushDuel.EquipTarget(target))
```

[Read the call in RDEquip.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDEquip.lua#L20)
