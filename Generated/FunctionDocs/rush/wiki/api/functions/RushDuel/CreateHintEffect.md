# RushDuel.CreateHintEffect

Alias: `RD.CreateHintEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateHintEffect(Effect e, int desc, int player, int s_range, int o_range, int reset) -> Effect
```

## Description

Registers a player-targeted client hint lasting until reset. Use it alongside a separate effect when a card also imposes a gameplay restriction. Ecliceras Drakon installs this hint and then calls RD.CreateAttackLimitEffect to enforce its attack limit.

## Parameters

- `e` `Effect` — Source effect whose handler owns the hint.
- `desc` `int` — Message description ID.
- `player` `int` — Player registering the hint.
- `s_range` `int` — 1 to mark the registering player, 0 to omit.
- `o_range` `int` — 1 to mark the opponent, 0 to omit.
- `reset` `int` — Reset mask which ends the hint.

## Returns

- `Effect`: Registered hint effect.

## Example

```lua
-- Ecliceras Drakon (c120109033.lua), inside its operation.
RD.CreateHintEffect(e,aux.Stringid(m,1),tp,1,0,RESET_PHASE+PHASE_END)
RD.CreateAttackLimitEffect(e,cm.atktg,tp,LOCATION_MZONE,0,RESET_PHASE+PHASE_END)
```

## Source

[`Rush/Utilities/RDBase.lua:165`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDBase.lua#L165)

```lua
function RushDuel.CreateHintEffect(e, desc, player, s_range, o_range, reset)
    local e1 = Effect.CreateEffect(e:GetHandler())
    e1:SetDescription(desc)
    e1:SetType(EFFECT_TYPE_FIELD)
    e1:SetProperty(EFFECT_FLAG_PLAYER_TARGET + EFFECT_FLAG_CLIENT_HINT)
    e1:SetTargetRange(s_range, o_range)
    e1:SetReset(reset)
    Duel.RegisterEffect(e1, player)
    return e1
end
```
