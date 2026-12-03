# RushDuel.SetFusionEffectParameter

Alias: `RD.SetFusionEffectParameter`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SetFusionEffectParameter(e)
```

## Description

Sets the current Fusion effect. If it has EFFECT_FLAG_SPSUM_PARAM, reads its two labels as the minimum and maximum material counts. Calling with nil clears the effect and both bounds.

### Upstream source comment

```text
融合召唤 - 设置融合效果的额外参数
```


## Source

[`Rush/Utilities/RDFusion.lua:378`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L378)

::: details Read the full Lua implementation

```lua
function RushDuel.SetFusionEffectParameter(e)
    if e then
        RushDuel.CurrentFusionEffect = e
        if e:IsHasProperty(EFFECT_FLAG_SPSUM_PARAM) then
            local min, max = e:GetLabel()
            RushDuel.MinFusionMaterialCount = min
            RushDuel.MaxFusionMaterialCount = max
        else
            RushDuel.MinFusionMaterialCount = nil
            RushDuel.MaxFusionMaterialCount = nil
        end
    else
        RushDuel.CurrentFusionEffect = nil
        RushDuel.MinFusionMaterialCount = nil
        RushDuel.MaxFusionMaterialCount = nil
    end
end
```

:::

## Used By

The Rush library uses this helper inside [`RushDuel.FusionSpecialSummonFilter`](/rush/api/functions/RushDuel/FusionSpecialSummonFilter).

```lua
RushDuel.SetFusionEffectParameter(e)
```

[Read the call in RDFusion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L401)

Also used by [`RushDuel.ExecuteFusionSummon`](/rush/api/functions/RushDuel/ExecuteFusionSummon).
