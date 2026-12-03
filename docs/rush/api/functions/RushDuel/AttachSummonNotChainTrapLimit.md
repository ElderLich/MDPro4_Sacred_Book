# RushDuel.AttachSummonNotChainTrapLimit

Alias: `RD.AttachSummonNotChainTrapLimit`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachSummonNotChainTrapLimit(e, rp, tp)
```

## Description

Chain-limit predicate for a Summon response. Returns false when the opposing player tries to activate a Trap Card and permits other responses.


## Source

[`Rush/Utilities/RDContinuous.lua:62`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDContinuous.lua#L62)

```lua
function RushDuel.AttachSummonNotChainTrapLimit(e, rp, tp)
    return not (rp ~= tp and e:IsHasType(EFFECT_TYPE_ACTIVATE) and e:IsActiveType(TYPE_TRAP))
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.ContinuousSummonNotChainTrap`](/rush/api/functions/RushDuel/ContinuousSummonNotChainTrap).

```lua
Duel.SetChainLimitTillChainEnd(RushDuel.AttachSummonNotChainTrapLimit)
```

[Read the call in RDContinuous.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDContinuous.lua#L30)
