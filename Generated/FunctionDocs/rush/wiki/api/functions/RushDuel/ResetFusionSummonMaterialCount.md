# RushDuel.ResetFusionSummonMaterialCount

Alias: `RD.ResetFusionSummonMaterialCount`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ResetFusionSummonMaterialCount(e)
```

## Description

Sets the effect's property and label to zero after a temporary Fusion material-count restriction. This clears other property flags on that effect as well.

### Upstream source comment

```text
重置进行融合召唤的素材数量限制 (需要使用 Property 和 Label)
```


## Source

[`Rush/Utilities/RDFusion.lua:614`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L614)

```lua
function RushDuel.ResetFusionSummonMaterialCount(e)
    e:SetProperty(0)
    e:SetLabel(0)
end
```
