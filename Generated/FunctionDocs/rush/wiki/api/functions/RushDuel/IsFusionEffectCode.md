# RushDuel.IsFusionEffectCode

Alias: `RD.IsFusionEffectCode`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsFusionEffectCode(code)
```

## Description

Checks whether the handler of RD.CurrentFusionEffect has the supplied passcode. Returns false outside a Rush Fusion effect context.

### Upstream source comment

```text
条件: 当前的融合效果的卡片编号
```


## Source

[`Rush/Utilities/RDCondition.lua:144`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L144)

```lua
function RushDuel.IsFusionEffectCode(code)
    if RD.CurrentFusionEffect then
        return RD.CurrentFusionEffect:GetHandler():IsCode(code)
    end
    return false
end
```
