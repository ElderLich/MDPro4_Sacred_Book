# RushDuel.AttachAttackNotChainTrapLimit

Alias: `RD.AttachAttackNotChainTrapLimit`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachAttackNotChainTrapLimit(e, rp, tp)
```

## Description

Chain-limit predicate for an attack declaration. Rejects an opposing Trap Card activation while allowing other chain links.


## Source

[`Rush/Utilities/RDContinuous.lua:80`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDContinuous.lua#L80)

```lua
function RushDuel.AttachAttackNotChainTrapLimit(e, rp, tp)
    return not (rp ~= tp and e:IsHasType(EFFECT_TYPE_ACTIVATE) and e:IsActiveType(TYPE_TRAP))
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AttackNotChainTrapOperation`](/rush/api/functions/RushDuel/AttackNotChainTrapOperation).

```lua
Duel.SetChainLimitTillChainEnd(RushDuel.AttachAttackNotChainTrapLimit)
```

[Read the call in RDContinuous.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDContinuous.lua#L78)
