# RushDuel.CheckValueEffectIndesType

Alias: `RD.CheckValueEffectIndesType`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CheckValueEffectIndesType(player, effects, value)
```

## Description

Returns whether a proposed destruction protection adds an uncovered effect-type bit for either player. It combines existing non-ignored grants, swapping the masks for grants whose handler and owner players differ. An existing blanket value of 1 blocks a further grant.

### Upstream source comment

```text
判断： 是否可以赋予效果破坏抗性
```


## Source

[`Rush/Utilities/RDValue.lua:125`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDValue.lua#L125)

::: details Read the full Lua implementation

```lua
function RushDuel.CheckValueEffectIndesType(player, effects, value)
    local attachs_s, attachs_o = 0, 0
    for _, effect in ipairs(effects) do
        local val = effect:GetValue()
        if val == 1 then
            -- 全破坏抗性, 无法再赋予其他抗性
            return false
        else
            -- 已有抗性全部叠加
            local ignore, s_type, o_type = val(nil)
            if not ignore then
                if effect:GetHandlerPlayer() ~= effect:GetOwnerPlayer() then
                    s_type, o_type = o_type, s_type
                end
                attachs_s = attachs_s | s_type
                attachs_o = attachs_o | o_type
            end
        end
    end
    -- 判断抗性是否有变化
    local _, s_type, o_type = value(nil)
    return (attachs_s | s_type) ~= attachs_s or (attachs_o | o_type) ~= attachs_o
end
```

:::

## Used By

The Rush library uses this helper inside [`RushDuel.IsCanAttachEffectIndes`](/rush/api/functions/RushDuel/IsCanAttachEffectIndes).

```lua
return RushDuel.CheckValueEffectIndesType(player, effects, value)
```

[Read the call in RDCondition.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L322)
