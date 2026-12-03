# RushDuel.FusionSummonFlagOperation

Alias: `RD.FusionSummonFlagOperation`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FusionSummonFlagOperation(e, tp, eg, ep, ev, re, r, rp)
```

## Description

Places the listener's flag code on the Fusion Summoned monster until a standard event reset.


## Source

[`Rush/Utilities/RDSummon.lua:322`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L322)

```lua
function RushDuel.FusionSummonFlagOperation(e, tp, eg, ep, ev, re, r, rp)
    e:GetHandler():RegisterFlagEffect(e:GetLabel(), RESET_EVENT + RESETS_STANDARD, 0, 1)
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.CreateFusionSummonFlag`](/rush/api/functions/RushDuel/CreateFusionSummonFlag).

```lua
e1:SetOperation(RushDuel.FusionSummonFlagOperation)
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L315)
