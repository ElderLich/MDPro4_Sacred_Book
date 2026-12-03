# RushDuel.BattleDestroyToGraveCondition

Alias: `RD.BattleDestroyToGraveCondition`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.BattleDestroyToGraveCondition(condition)
```

## Description

Returns an event condition that requires the handler to remain related to battle and its battle target to be a monster in the GY. A supplied condition must also pass.


## Source

[`Rush/Utilities/RDContinuous.lua:96`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDContinuous.lua#L96)

```lua
function RushDuel.BattleDestroyToGraveCondition(condition)
    return function(e, tp, eg, ep, ev, re, r, rp)
        local c = e:GetHandler()
        local tc = c:GetBattleTarget()
        return c:IsRelateToBattle() and tc:IsLocation(LOCATION_GRAVE) and tc:IsType(TYPE_MONSTER) and (not condition or condition(e, tp, eg, ep, ev, re, r, rp))
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.ContinuousBattleDestroyToGrave`](/rush/api/functions/RushDuel/ContinuousBattleDestroyToGrave).

```lua
e1:SetCondition(RushDuel.BattleDestroyToGraveCondition(condition))
```

[Read the call in RDContinuous.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDContinuous.lua#L89)
