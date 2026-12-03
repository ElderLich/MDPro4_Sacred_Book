# RushDuel.GetEffectValues

Alias: `RD.GetEffectValues`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GetEffectValues(card, code)
```

## Description

Returns an array of the values stored on matching effects created through the Rush attachment helper. Function-valued effects are returned as callbacks.

### Upstream source comment

```text
获取效果值列表
```


## Source

[`Rush/Utilities/RDBase.lua:303`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDBase.lua#L303)

```lua
function RushDuel.GetEffectValues(card, code)
    local effects = RushDuel.GetAttachEffects(card, code)
    local values = {}
    for i, effect in ipairs(effects) do
        values[i] = effect:GetValue()
    end
    return values
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.IsCanAttachExtraAttack`](/rush/api/functions/RushDuel/IsCanAttachExtraAttack).

```lua
local values = RushDuel.GetEffectValues(card, EFFECT_EXTRA_ATTACK)
```

[Read the call in RDCondition.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L255)

Also used by [`RushDuel.IsCanAttachExtraAttackMonster`](/rush/api/functions/RushDuel/IsCanAttachExtraAttackMonster), [`RushDuel.IsCanAttachDoubleTribute`](/rush/api/functions/RushDuel/IsCanAttachDoubleTribute), [`RushDuel.IsCanAttachTripleTribute`](/rush/api/functions/RushDuel/IsCanAttachTripleTribute), [`RushDuel.IsCanAttachBattleIndes`](/rush/api/functions/RushDuel/IsCanAttachBattleIndes), [`RushDuel.IsCanAttachCannotToHandEffect`](/rush/api/functions/RushDuel/IsCanAttachCannotToHandEffect), [`RushDuel.IsCanAttachCannotToDeckEffect`](/rush/api/functions/RushDuel/IsCanAttachCannotToDeckEffect).
