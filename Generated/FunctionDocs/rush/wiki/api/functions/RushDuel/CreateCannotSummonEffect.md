# RushDuel.CreateCannotSummonEffect

Alias: `RD.CreateCannotSummonEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateCannotSummonEffect(e, desc, target, player, s_range, o_range, reset)
```

## Description

Registers and returns a Normal Summon restriction on the selected players until reset. Pass target to limit which monsters they cannot Summon.

### Upstream source comment

```text
创建限制: 不能召唤怪兽
```


## Source

[`Rush/Utilities/RDLimit.lua:109`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLimit.lua#L109)

```lua
function RushDuel.CreateCannotSummonEffect(e, desc, target, player, s_range, o_range, reset)
    local e1 = Effect.CreateEffect(e:GetHandler())
    e1:SetDescription(desc)
    e1:SetType(EFFECT_TYPE_FIELD)
    e1:SetCode(EFFECT_CANNOT_SUMMON)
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
