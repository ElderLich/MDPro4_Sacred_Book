# RushDuel.CreatePlayerTargetGlobalEffect

Alias: `RD.CreatePlayerTargetGlobalEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreatePlayerTargetGlobalEffect(code, value)
```

## Description

Registers and returns a global field effect of the supplied code targeting both players. Supply value when the effect code needs one.

### Upstream source comment

```text
创建效果: 玩家对象的全局效果
```


## Source

[`Rush/Utilities/RDBase.lua:136`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDBase.lua#L136)

```lua
function RushDuel.CreatePlayerTargetGlobalEffect(code, value)
    local e1 = Effect.GlobalEffect()
    e1:SetType(EFFECT_TYPE_FIELD)
    e1:SetCode(code)
    e1:SetProperty(EFFECT_FLAG_PLAYER_TARGET)
    e1:SetTargetRange(1, 1)
    if value ~= nil then
        e1:SetValue(value)
    end
    Duel.RegisterEffect(e1, 0)
    return e1
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.InitRule`](/rush/api/functions/RushDuel/InitRule).

```lua
RushDuel.CreatePlayerTargetGlobalEffect(EFFECT_DRAW_COUNT, function()
```

[Read the call in RDRule.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRule.lua#L32)
