# RushDuel.CreateNoEffectDamageEffect

Alias: `RD.CreateNoEffectDamageEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateNoEffectDamageEffect(e, desc, value, player, s_range, o_range, reset)
```

## Description

Registers a damage-changing effect and an effect-damage prevention effect for the selected players, both using value. Returns both so the caller can adjust either effect.

### Upstream source comment

```text
创建限制: 不会受到效果伤害
```


## Source

[`Rush/Utilities/RDLimit.lua:411`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLimit.lua#L411)

```lua
function RushDuel.CreateNoEffectDamageEffect(e, desc, value, player, s_range, o_range, reset)
    local e1 = Effect.CreateEffect(e:GetHandler())
    e1:SetDescription(desc)
    e1:SetType(EFFECT_TYPE_FIELD)
    e1:SetCode(EFFECT_CHANGE_DAMAGE)
    e1:SetProperty(EFFECT_FLAG_PLAYER_TARGET + EFFECT_FLAG_CLIENT_HINT)
    e1:SetTargetRange(s_range, o_range)
    e1:SetValue(value)
    e1:SetReset(reset)
    Duel.RegisterEffect(e1, player)
    local e2 = e1:Clone()
    e2:SetCode(EFFECT_NO_EFFECT_DAMAGE)
    Duel.RegisterEffect(e2, player)
    return e1, e2
end
```
