# Duel.IsPlayerAffectedByEffect

## Signature

```lua
Duel.IsPlayerAffectedByEffect(int player, int code) -> Effect|nil,...
```

## Description

Returns each Effect with this code currently applying to player that passes its count-limit check, as separate Lua return values. Returns nil if none qualify.
A single assignment receives the first matching Effect. Use {Duel.IsPlayerAffectedByEffect(player,code)} to collect every match and iterate with ipairs.

## How To Use It

Double Summon checks the highest Normal Summon count already granted to the player. It collects the matching effects, then reads each value:

```lua
local ct=0
local ce={Duel.IsPlayerAffectedByEffect(tp,EFFECT_SET_SUMMON_COUNT_LIMIT)}
for _,te in ipairs(ce) do
    ct=math.max(ct,te:GetValue())
end
return ct<2
```

With no matching effects, the loop runs zero times. An existing value of 2 or higher prevents activation. Assigning the call to one local would discard any later matches. [Double Summon](https://github.com/Fluorohydride/ygopro-scripts/blob/032545d1b1911be036e1017202eba4fdca112fe7/c43422537.lua#L11-L19)

## Related Functions

- [Effect.GetValue](/api/functions/Effect/GetValue)
- [Duel.RegisterEffect](/api/functions/Duel/RegisterEffect)

## Parameters

- `player` `int`
- `code` `int`

## Returns

- `Effect|nil`
- `...`

## Source

- [`libduel.cpp:5047`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5047)
- [`Define/def.lua:3336`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3336)
