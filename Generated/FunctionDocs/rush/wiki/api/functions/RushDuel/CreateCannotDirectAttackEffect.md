# RushDuel.CreateCannotDirectAttackEffect

Alias: `RD.CreateCannotDirectAttackEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateCannotDirectAttackEffect(e, target, player, s_range, o_range, reset)
```

## Description

Blocks direct attacks by monsters in the supplied location ranges until reset, regardless of immunity. Use target to narrow the affected monsters. Returns the registered effect.

### Upstream source comment

```text
创建限制: 不能直接攻击
```


## Source

[`Rush/Utilities/RDLimit.lua:75`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLimit.lua#L75)

```lua
function RushDuel.CreateCannotDirectAttackEffect(e, target, player, s_range, o_range, reset)
    local e1 = Effect.CreateEffect(e:GetHandler())
    e1:SetType(EFFECT_TYPE_FIELD)
    e1:SetCode(EFFECT_CANNOT_DIRECT_ATTACK)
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
