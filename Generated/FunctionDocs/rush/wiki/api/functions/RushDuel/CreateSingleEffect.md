# RushDuel.CreateSingleEffect

Alias: `RD.CreateSingleEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateSingleEffect(e, desc, card, code, value, reset, forced)
```

## Description

Registers and returns a single effect on card, owned by e's handler and labeled FLAG_ATTACH_EFFECT for later lookup. Optional desc shows a client hint. Value and reset are applied when supplied.

### Upstream source comment

```text
创建效果: Buff类效果
```


## Source

[`Rush/Utilities/RDBase.lua:176`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDBase.lua#L176)

::: details Read the full Lua implementation

```lua
function RushDuel.CreateSingleEffect(e, desc, card, code, value, reset, forced)
    local e1 = Effect.CreateEffect(e:GetHandler())
    e1:SetType(EFFECT_TYPE_SINGLE)
    e1:SetCode(code)
    if desc ~= nil then
        e1:SetDescription(desc)
        e1:SetProperty(EFFECT_FLAG_CLIENT_HINT)
    end
    e1:SetLabel(FLAG_ATTACH_EFFECT)
    if value ~= nil then
        e1:SetValue(value)
    end
    if reset ~= nil then
        e1:SetReset(reset)
    end
    card:RegisterEffect(e1, forced)
    return e1
end
```

:::
