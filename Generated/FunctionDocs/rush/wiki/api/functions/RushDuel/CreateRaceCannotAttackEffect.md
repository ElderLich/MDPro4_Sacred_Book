# RushDuel.CreateRaceCannotAttackEffect

Alias: `RD.CreateRaceCannotAttackEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateRaceCannotAttackEffect(Effect e, int desc, int race, int player, int s_range, int o_range, int reset) -> Effect,Effect
```

## Description

Registers an attack restriction for monsters matching race and a player hint carrying the same race mask. The two side selectors are 0 or 1. Each enabled side becomes LOCATION_MZONE for the restriction. Use CreateAttackLimitEffect for a custom card predicate.

## Parameters

- `e` `Effect` — Resolving source effect.
- `desc` `int` — Description ID for the restriction hint.
- `race` `int` — Race mask for the monsters that cannot attack.
- `player` `int` — Player registering the effects.
- `s_range` `int` — 1 to restrict this player's monsters, 0 to leave them eligible.
- `o_range` `int` — 1 to restrict the opponent's monsters, 0 to leave them eligible.
- `reset` `int` — Reset mask for both effects.

## Returns

- `Effect`: Registered EFFECT_CANNOT_ATTACK restriction.
- `Effect`: Registered Rush race restriction and client hint.

## Example

```lua
-- Royal Rebel's Blues (c120109004.lua) restricts its player's non-Fiends through the End Phase.
RD.CreateRaceCannotAttackEffect(e,aux.Stringid(m,1),RACE_ALL-RACE_FIEND,
    tp,1,0,RESET_PHASE+PHASE_END)
```

## Source

[`Rush/Utilities/RDLimit.lua:45`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLimit.lua#L45)

::: details Read the full Lua implementation

```lua
function RushDuel.CreateRaceCannotAttackEffect(e, desc, race, player, s_range, o_range, reset)
    local s_target, o_traget = 0, 0
    if s_range == 1 then
        s_target = LOCATION_MZONE
    end
    if o_range == 1 then
        o_traget = LOCATION_MZONE
    end
    local e1 = Effect.CreateEffect(e:GetHandler())
    e1:SetType(EFFECT_TYPE_FIELD)
    e1:SetCode(EFFECT_CANNOT_ATTACK)
    e1:SetProperty(EFFECT_FLAG_IGNORE_IMMUNE)
    e1:SetTargetRange(s_target, o_traget)
    e1:SetTarget(function(e, c)
        return c:IsRace(race)
    end)
    e1:SetReset(reset)
    Duel.RegisterEffect(e1, player)
    local e2 = Effect.CreateEffect(e:GetHandler())
    e2:SetDescription(desc)
    e2:SetType(EFFECT_TYPE_FIELD)
    e2:SetCode(EFFECT_PLAYER_RACE_CANNOT_ATTACK)
    e2:SetProperty(EFFECT_FLAG_PLAYER_TARGET + EFFECT_FLAG_CLIENT_HINT)
    e2:SetTargetRange(s_range, o_range)
    e2:SetValue(race)
    e2:SetReset(reset)
    Duel.RegisterEffect(e2, player)
    return e1, e2
end
```

:::
