# RushDuel.HandConfirmSpecialSummonOperation

Alias: `RD.HandConfirmSpecialSummonOperation`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.HandConfirmSpecialSummonOperation(e, tp, eg, ep, ev, re, r, rp, c)
```

## Description

Reveals the single hand card saved on the effect to the opponent, then shuffles the summoning player's hand.


## Source

[`Rush/Utilities/RDSummon.lua:441`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L441)

```lua
function RushDuel.HandConfirmSpecialSummonOperation(e, tp, eg, ep, ev, re, r, rp, c)
    local tc = e:GetLabelObject()
    Duel.ConfirmCards(1 - tp, tc)
    Duel.ShuffleHand(tp)
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddHandConfirmSpecialSummonProcedure`](/rush/api/functions/RushDuel/AddHandConfirmSpecialSummonProcedure).

```lua
local op = RushDuel.HandConfirmSpecialSummonOperation
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L414)
