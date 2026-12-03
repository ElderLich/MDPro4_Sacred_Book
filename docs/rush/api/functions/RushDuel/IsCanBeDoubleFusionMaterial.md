# RushDuel.IsCanBeDoubleFusionMaterial

Alias: `RD.IsCanBeDoubleFusionMaterial`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanBeDoubleFusionMaterial(card, code)
```

## Description

Looks for EFFECT_DOUBLE_FUSION_MATERIAL with value equal to code. On the first match it returns the optional target callback's result for this card, or true if there is no callback.

### Upstream source comment

```text
条件: 是否可以作为2只数量的融合术素材
```


## Source

[`Rush/Utilities/RDCondition.lua:151`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L151)

```lua
function RushDuel.IsCanBeDoubleFusionMaterial(card, code)
    local effects = {card:IsHasEffect(EFFECT_DOUBLE_FUSION_MATERIAL)}
    for i, effect in ipairs(effects) do
        local value = effect:GetValue()
        if value == code then
            local target = effect:GetTarget()
            if target then
                return target(effect, card)
            end
            return true
        end
    end
    return false
end
```

## Used By

[Explore 3 Rush card scripts referencing `RushDuel.IsCanBeDoubleFusionMaterial`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.IsCanBeDoubleFusionMaterial).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Tamabot King Golem | `120285039` | [Rush/Scripts/c120285039.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120285039.lua) | 1 |
| Deep Space Yggdrago | `120260007` | [Rush/Scripts/c120260007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120260007.lua) | 1 |
| Blue-Eyes Ultimate Dragon | `120252001` | [Rush/Scripts/c120252001.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120252001.lua) | 1 |

## Script Examples

### Tamabot King Golem (`120285039`)

Source: [Rush/Scripts/c120285039.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120285039.lua)

```lua
end
function cm.exfilter(c)
	return RD.IsCanBeDoubleFusionMaterial(c,120285039)
end
function cm.check(g,tp,fc,chkf)
```

### Deep Space Yggdrago (`120260007`)

Source: [Rush/Scripts/c120260007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120260007.lua)

```lua
end
function cm.exfilter(c)
	return RD.IsCanBeDoubleFusionMaterial(c,120260007)
end
function cm.check(g,tp,fc,chkf)
```

### Blue-Eyes Ultimate Dragon (`120252001`)

Source: [Rush/Scripts/c120252001.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120252001.lua)

```lua
end
function cm.exfilter(c)
	return RD.IsCanBeDoubleFusionMaterial(c,120252001)
end
function cm.check(g,tp,fc,chkf)
```
