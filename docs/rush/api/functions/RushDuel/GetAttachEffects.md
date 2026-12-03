# RushDuel.GetAttachEffects

Alias: `RD.GetAttachEffects`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GetAttachEffects(card, code)
```

## Description

Returns a Lua array of effects on card with the requested code and the FLAG_ATTACH_EFFECT label set by CreateSingleEffect.

### Upstream source comment

```text
获取附加的效果
```


## Source

[`Rush/Utilities/RDBase.lua:291`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDBase.lua#L291)

```lua
function RushDuel.GetAttachEffects(card, code)
    local effects = {card:IsHasEffect(code)}
    local attachs = {}
    for i, effect in ipairs(effects) do
        if effect:GetLabel() == FLAG_ATTACH_EFFECT then
            table.insert(attachs, effect)
        end
    end
    return attachs
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.GetEffectValues`](/rush/api/functions/RushDuel/GetEffectValues).

```lua
local effects = RushDuel.GetAttachEffects(card, code)
```

[Read the call in RDBase.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDBase.lua#L304)

Also used by [`RushDuel.IsHasAttachEffect`](/rush/api/functions/RushDuel/IsHasAttachEffect), [`RushDuel.IsCanAttachEffectIndes`](/rush/api/functions/RushDuel/IsCanAttachEffectIndes).
