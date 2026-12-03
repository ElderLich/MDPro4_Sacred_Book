# RushDuel.CreateNoBattleDamageEffect

Alias: `RD.CreateNoBattleDamageEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateNoBattleDamageEffect(e, desc, player, s_range, o_range, reset)
```

## Description

Prevents the selected players from taking battle damage until reset. Returns the player-targeting effect with the supplied client hint.

### Upstream source comment

```text
创建限制: 不会受到战斗伤害
```


## Source

[`Rush/Utilities/RDLimit.lua:398`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLimit.lua#L398)

```lua
function RushDuel.CreateNoBattleDamageEffect(e, desc, player, s_range, o_range, reset)
    local e1 = Effect.CreateEffect(e:GetHandler())
    e1:SetDescription(desc)
    e1:SetType(EFFECT_TYPE_FIELD)
    e1:SetCode(EFFECT_AVOID_BATTLE_DAMAGE)
    e1:SetProperty(EFFECT_FLAG_PLAYER_TARGET + EFFECT_FLAG_CLIENT_HINT)
    e1:SetTargetRange(s_range, o_range)
    e1:SetValue(1)
    e1:SetReset(reset)
    Duel.RegisterEffect(e1, player)
    return e1
end
```
