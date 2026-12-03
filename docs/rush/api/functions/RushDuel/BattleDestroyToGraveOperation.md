# RushDuel.BattleDestroyToGraveOperation

Alias: `RD.BattleDestroyToGraveOperation`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.BattleDestroyToGraveOperation(operation)
```

## Description

Returns an event callback that appends the handler's current battle target to the arguments passed to operation.


## Source

[`Rush/Utilities/RDContinuous.lua:103`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDContinuous.lua#L103)

```lua
function RushDuel.BattleDestroyToGraveOperation(operation)
    return function(e, tp, eg, ep, ev, re, r, rp)
        local tc = e:GetHandler():GetBattleTarget()
        operation(e, tp, eg, ep, ev, re, r, rp, tc)
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.ContinuousBattleDestroyToGrave`](/rush/api/functions/RushDuel/ContinuousBattleDestroyToGrave).

```lua
e1:SetOperation(RushDuel.BattleDestroyToGraveOperation(operation))
```

[Read the call in RDContinuous.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDContinuous.lua#L90)
