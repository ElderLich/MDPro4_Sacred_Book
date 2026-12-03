# RushDuel.MaximumSummonOperation

Alias: `RD.MaximumSummonOperation`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.MaximumSummonOperation(left_code, right_code)
```

## Description

Builds the procedure that sends the player's Monster Zone cards to the GY by rule, places the left and right pieces on their respective sides, attaches them to the center as materials and enables Maximum Mode.


## Source

[`Rush/Utilities/RDMaximum.lua:117`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDMaximum.lua#L117)

::: details Read the full Lua implementation

```lua
function RushDuel.MaximumSummonOperation(left_code, right_code)
    return function(e, tp, eg, ep, ev, re, r, rp, c, og, min, max)
        local fg = Duel.GetFieldGroup(tp, LOCATION_MZONE, 0)
        Duel.SendtoGrave(fg, REASON_RULE)
        local mg = e:GetLabelObject()
        local left = mg:GetFirst()
        local right = mg:GetNext()
        if left:IsCode(right_code) then
            left, right = right, left
        end
        Duel.MoveToField(left, tp, tp, LOCATION_MZONE, POS_FACEUP_ATTACK, false, 0x2)
        Duel.MoveToField(right, tp, tp, LOCATION_MZONE, POS_FACEUP_ATTACK, false, 0x8)
        c:SetMaterial(mg)
        Duel.Overlay(c, mg)
        mg:DeleteGroup()
        RushDuel.EnableMaximumMode(c, RESET_EVENT + 0xff0000)
    end
end
```

:::

## Used By

The Rush library uses this helper inside [`RushDuel.AddMaximumProcedure`](/rush/api/functions/RushDuel/AddMaximumProcedure).

```lua
RushDuel.MaximumSummonOperation(left_code, right_code), RushDuel.MaximumSummonValue, POS_FACEUP_ATTACK)
```

[Read the call in RDMaximum.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDMaximum.lua#L48)
