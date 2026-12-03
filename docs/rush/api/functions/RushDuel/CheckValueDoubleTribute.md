# RushDuel.CheckValueDoubleTribute

Alias: `RD.CheckValueDoubleTribute`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CheckValueDoubleTribute(values, value)
```

## Description

Tests a proposed double-Tribute callback against existing grant values. A blanket grant blocks another grant, as does a non-ignored callback with the same seven filter fields. A new blanket grant can extend an existing limited grant.

### Upstream source comment

```text
判断： 是否可以赋予双重解放
```


## Source

[`Rush/Utilities/RDValue.lua:82`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDValue.lua#L82)

::: details Read the full Lua implementation

```lua
function RushDuel.CheckValueDoubleTribute(values, value)
    local _, info = value(nil)
    for _, val in ipairs(values) do
        if val == 1 then
            -- 全范围双重解放, 无法再赋予双重解放
            return false
        else
            -- 已有抗性全部叠加
            local ignore, attach_info = val(nil)
            if not ignore then
                if attach_info == 1 then
                    -- 全范围双重解放, 无法再赋予双重解放
                    return false
                elseif info == 1 then
                    -- 全范围双重解放, 无需判断
                elseif not RushDuel._private_is_double_tribute_info_different(info, attach_info) then
                    -- 已存在相同的双重解放效果
                    return false
                end
            end
        end
    end
    return true
end
```

:::

## Used By

The Rush library uses this helper inside [`RushDuel.IsCanAttachDoubleTribute`](/rush/api/functions/RushDuel/IsCanAttachDoubleTribute).

```lua
return RushDuel.CheckValueDoubleTribute(values, value)
```

[Read the call in RDCondition.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L289)

Also used by [`RushDuel.IsCanAttachTripleTribute`](/rush/api/functions/RushDuel/IsCanAttachTripleTribute).
