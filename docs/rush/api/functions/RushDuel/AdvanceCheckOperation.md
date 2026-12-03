# RushDuel.AdvanceCheckOperation

Alias: `RD.AdvanceCheckOperation`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AdvanceCheckOperation(e, tp, eg, ep, ev, re, r, rp)
```

## Description

Places the flag code stored by the linked material check on the summoned monster, with the standard event resets.


## Source

[`Rush/Utilities/RDSummon.lua:209`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L209)

```lua
function RushDuel.AdvanceCheckOperation(e, tp, eg, ep, ev, re, r, rp)
    e:GetHandler():RegisterFlagEffect(e:GetLabelObject():GetLabel(), RESET_EVENT + RESETS_STANDARD, 0, 1)
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.CreateAdvanceCheck`](/rush/api/functions/RushDuel/CreateAdvanceCheck).

```lua
e2:SetOperation(RushDuel.AdvanceCheckOperation)
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L202)
