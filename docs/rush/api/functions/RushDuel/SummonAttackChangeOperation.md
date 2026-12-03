# RushDuel.SummonAttackChangeOperation

Alias: `RD.SummonAttackChangeOperation`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SummonAttackChangeOperation(attack)
```

## Description

Builds the summon operation that applies EFFECT_SET_BASE_ATTACK to the handler in its Monster Zone. The supplied ATK replaces its base ATK for the duration of the registered reset.

### Upstream source comment

```text
改变攻击力的召唤效果
```


## Source

[`Rush/Utilities/RDSummon.lua:155`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L155)

```lua
function RushDuel.SummonAttackChangeOperation(attack)
    return function(e, tp, eg, ep, ev, re, r, rp)
        local c = e:GetHandler()
        local e1 = Effect.CreateEffect(c)
        e1:SetType(EFFECT_TYPE_SINGLE)
        e1:SetCode(EFFECT_SET_BASE_ATTACK)
        e1:SetProperty(EFFECT_FLAG_SINGLE_RANGE)
        e1:SetRange(LOCATION_MZONE)
        e1:SetValue(attack)
        e1:SetReset(RESET_EVENT + 0xff0000)
        c:RegisterEffect(e1)
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddHealthySummonProcedure`](/rush/api/functions/RushDuel/AddHealthySummonProcedure).

```lua
return RushDuel.AddSummonProcedureZero(card, desc, nil, RushDuel.SummonAttackChangeOperation(attack))
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L171)

Also used by [`RushDuel.AddPrimeSummonProcedure`](/rush/api/functions/RushDuel/AddPrimeSummonProcedure).
