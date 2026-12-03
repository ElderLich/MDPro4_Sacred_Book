# RushDuel.CreateAttackLimitEffect

Alias: `RD.CreateAttackLimitEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateAttackLimitEffect(Effect e, function|nil target, int player, int s_range, int o_range, int reset) -> Effect
```

## Description

Registers a field effect that prevents attacks by cards in the supplied location masks which match target. With a nil target it covers every card in range. The restriction ignores immunity and lasts until reset.

## Parameters

- `e` `Effect` — Resolving source effect.
- `target` `function|nil` — Effect target callback receiving the restriction effect and a candidate Card.
- `player` `int` — Player registering the field effect.
- `s_range` `int` — Locations on the registering player's side.
- `o_range` `int` — Locations on the other side.
- `reset` `int` — Reset mask for the restriction.

## Returns

- `Effect`: Registered EFFECT_CANNOT_ATTACK field effect.

## Example

```lua
-- Ecliceras Drakon (c120109033.lua) prevents its player's Level 6 or lower Effect Monsters from attacking.
RD.CreateAttackLimitEffect(e,cm.atktg,tp,LOCATION_MZONE,0,RESET_PHASE+PHASE_END)
-- cm.atktg(e,c) returns c:IsType(TYPE_EFFECT) and c:IsLevelBelow(6).
```

## Source

[`Rush/Utilities/RDLimit.lua:5`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLimit.lua#L5)

```lua
function RushDuel.CreateAttackLimitEffect(e, target, player, s_range, o_range, reset)
    local e1 = Effect.CreateEffect(e:GetHandler())
    e1:SetType(EFFECT_TYPE_FIELD)
    e1:SetCode(EFFECT_CANNOT_ATTACK)
    e1:SetProperty(EFFECT_FLAG_IGNORE_IMMUNE)
    e1:SetTargetRange(s_range, o_range)
    if target ~= nil then
        e1:SetTarget(target)
    end
    e1:SetReset(reset)
    Duel.RegisterEffect(e1, player)
    return e1
end
```
