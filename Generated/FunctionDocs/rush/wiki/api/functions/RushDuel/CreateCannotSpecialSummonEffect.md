# RushDuel.CreateCannotSpecialSummonEffect

Alias: `RD.CreateCannotSpecialSummonEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateCannotSpecialSummonEffect(e, desc, target, player, s_range, o_range, reset)
```

## Description

Registers and returns a player restriction on Special Summons. Use target to distinguish attempted Summons by monster, position, player, or summoning effect.

### Upstream source comment

```text
创建限制: 不能特殊召唤怪兽
```


## Source

[`Rush/Utilities/RDLimit.lua:149`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLimit.lua#L149)

```lua
function RushDuel.CreateCannotSpecialSummonEffect(e, desc, target, player, s_range, o_range, reset)
    local e1 = Effect.CreateEffect(e:GetHandler())
    e1:SetDescription(desc)
    e1:SetType(EFFECT_TYPE_FIELD)
    e1:SetCode(EFFECT_CANNOT_SPECIAL_SUMMON)
    e1:SetProperty(EFFECT_FLAG_PLAYER_TARGET + EFFECT_FLAG_CLIENT_HINT)
    e1:SetTargetRange(s_range, o_range)
    if target ~= nil then
        e1:SetTarget(target)
    end
    e1:SetReset(reset)
    Duel.RegisterEffect(e1, player)
    return e1
end
```
