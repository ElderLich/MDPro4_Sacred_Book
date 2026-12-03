# RushDuel.CreateCannotActivateMix

Alias: `RD.CreateCannotActivateMix`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateCannotActivateMix(e, desc, player, s_range, o_range, reset, value)
```

## Description

Registers and returns a player-targeting activation restriction with a client hint. Put the predicate that identifies prohibited activations in the last argument, after reset.

### Upstream source comment

```text
创建限制: 不能发动卡的效果
```


## Source

[`Rush/Utilities/RDLimit.lua:297`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLimit.lua#L297)

```lua
function RushDuel.CreateCannotActivateMix(e, desc, player, s_range, o_range, reset, value)
    local e1 = Effect.CreateEffect(e:GetHandler())
    e1:SetDescription(desc)
    e1:SetType(EFFECT_TYPE_FIELD)
    e1:SetCode(EFFECT_CANNOT_ACTIVATE)
    e1:SetProperty(EFFECT_FLAG_PLAYER_TARGET + EFFECT_FLAG_CLIENT_HINT)
    e1:SetTargetRange(s_range, o_range)
    e1:SetValue(value)
    e1:SetReset(reset)
    Duel.RegisterEffect(e1, player)
    return e1
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.CreateCannotActivateEffect`](/rush/api/functions/RushDuel/CreateCannotActivateEffect).

```lua
return RushDuel.CreateCannotActivateMix(e, desc, player, s_range, o_range, reset, value)
```

[Read the call in RDLimit.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLimit.lua#L311)

Also used by [`RushDuel.CreateCannotActivateTrapTurn`](/rush/api/functions/RushDuel/CreateCannotActivateTrapTurn), [`RushDuel.CreateCannotActivateTrapBattle`](/rush/api/functions/RushDuel/CreateCannotActivateTrapBattle), [`RushDuel.CreateCannotActivateSameCodeEffect`](/rush/api/functions/RushDuel/CreateCannotActivateSameCodeEffect).
