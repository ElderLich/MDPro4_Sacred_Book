# RushDuel.MaximumRedirectCondition

Alias: `RD.MaximumRedirectCondition`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.MaximumRedirectCondition(e, tp, eg, ep, ev, re, r, rp)
```

## Description

Checks the linked pre-leave effect's label. A nonzero destination means the battle opponent supplied a destruction redirect.


## Source

[`Rush/Utilities/RDMaximum.lua:154`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDMaximum.lua#L154)

```lua
function RushDuel.MaximumRedirectCondition(e, tp, eg, ep, ev, re, r, rp)
    return e:GetLabelObject():GetLabel() ~= 0
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddMaximumProcedure`](/rush/api/functions/RushDuel/AddMaximumProcedure).

```lua
e4:SetCondition(RushDuel.MaximumRedirectCondition)
```

[Read the call in RDMaximum.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDMaximum.lua#L81)
