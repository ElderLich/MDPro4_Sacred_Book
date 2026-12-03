# RushDuel.CreateCannotSelectBattleTargetEffect

Alias: `RD.CreateCannotSelectBattleTargetEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateCannotSelectBattleTargetEffect(e, condition, target, value, player, s_range, o_range, reset)
```

## Description

Restricts which battle targets affected attackers may select. The target callback chooses attackers and value identifies forbidden defenders. The restriction checks condition and the absence of the Rush attack-declaration flag. Returns the field effect.

### Upstream source comment

```text
创建限制: 不能选择攻击目标
```


## Source

[`Rush/Utilities/RDLimit.lua:89`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLimit.lua#L89)

::: details Read the full Lua implementation

```lua
function RushDuel.CreateCannotSelectBattleTargetEffect(e, condition, target, value, player, s_range, o_range, reset)
    local e1 = Effect.CreateEffect(e:GetHandler())
    e1:SetType(EFFECT_TYPE_FIELD)
    e1:SetCode(EFFECT_CANNOT_SELECT_BATTLE_TARGET)
    e1:SetProperty(EFFECT_FLAG_IGNORE_IMMUNE)
    e1:SetTargetRange(s_range, o_range)
    e1:SetCondition(function(e)
        return not RushDuel.IsAttacking(e) and (not condition or condition(e))
    end)
    if target ~= nil then
        e1:SetTarget(target)
    end
    if value ~= nil then
        e1:SetValue(value)
    end
    e1:SetReset(reset)
    Duel.RegisterEffect(e1, player)
    return e1
end
```

:::
