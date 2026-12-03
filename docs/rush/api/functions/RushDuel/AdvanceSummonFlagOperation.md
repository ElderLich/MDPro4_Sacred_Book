# RushDuel.AdvanceSummonFlagOperation

Alias: `RD.AdvanceSummonFlagOperation`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AdvanceSummonFlagOperation(e, tp, eg, ep, ev, re, r, rp)
```

## Description

Sets the flag code stored in the listener's label on the Tribute Summoned monster until a standard event reset.


## Source

[`Rush/Utilities/RDSummon.lua:303`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L303)

```lua
function RushDuel.AdvanceSummonFlagOperation(e, tp, eg, ep, ev, re, r, rp)
    e:GetHandler():RegisterFlagEffect(e:GetLabel(), RESET_EVENT + RESETS_STANDARD, 0, 1)
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.CreateAdvanceSummonFlag`](/rush/api/functions/RushDuel/CreateAdvanceSummonFlag).

```lua
e1:SetOperation(RushDuel.AdvanceSummonFlagOperation)
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L296)
