# RushDuel.SetFusionSummonMaterialCount

Alias: `RD.SetFusionSummonMaterialCount`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SetFusionSummonMaterialCount(e, min, max)
```

## Description

Stores min and max in the effect's labels and sets its property to EFFECT_FLAG_SPSUM_PARAM so Fusion checks can read them. This replaces previously set property flags.

### Upstream source comment

```text
设置进行融合召唤的素材数量限制 (需要使用 Property 和 Label)
```


## Source

[`Rush/Utilities/RDFusion.lua:608`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L608)

```lua
function RushDuel.SetFusionSummonMaterialCount(e, min, max)
    e:SetProperty(EFFECT_FLAG_SPSUM_PARAM)
    e:SetLabel(min, max)
end
```
