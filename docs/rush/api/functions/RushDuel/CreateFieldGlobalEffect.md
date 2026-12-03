# RushDuel.CreateFieldGlobalEffect

Alias: `RD.CreateFieldGlobalEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateFieldGlobalEffect(is_continuous, code, operation, limit)
```

## Description

Registers and returns a global field effect for code with the supplied operation. Set is_continuous for an event listener and pass limit to cap its uses.

### Upstream source comment

```text
创建效果: 影响全场的全局效果
```


## Source

[`Rush/Utilities/RDBase.lua:149`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDBase.lua#L149)

```lua
function RushDuel.CreateFieldGlobalEffect(is_continuous, code, operation, limit)
    local e1 = Effect.GlobalEffect()
    if is_continuous then
        e1:SetType(EFFECT_TYPE_FIELD + EFFECT_TYPE_CONTINUOUS)
    else
        e1:SetType(EFFECT_TYPE_FIELD)
    end
    if limit then
        e1:SetCountLimit(limit)
    end
    e1:SetCode(code)
    e1:SetOperation(operation)
    Duel.RegisterEffect(e1, 0)
    return e1
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.Init`](/rush/api/functions/RushDuel/Init).

```lua
RushDuel.CreateFieldGlobalEffect(true, EVENT_PHASE_START + PHASE_DRAW, function(e)
```

[Read the call in RDRule.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRule.lua#L15)

Also used by [`RushDuel.InitRule`](/rush/api/functions/RushDuel/InitRule), [`RushDuel.InitFlag`](/rush/api/functions/RushDuel/InitFlag).
