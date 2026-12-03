# RushDuel.SetFusionMaterial

Alias: `RD.SetFusionMaterial`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SetFusionMaterial(card, codes, min, max)
```

## Description

Records named Fusion materials and a count range on the card's script metadata without registering a summon procedure. Skips the update during effect copying.

### Upstream source comment

```text
手动添加融合素材列表
```


## Source

[`Rush/Utilities/RDFusion.lua:128`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L128)

```lua
function RushDuel.SetFusionMaterial(card, codes, min, max)
    if card:IsStatus(STATUS_COPYING_EFFECT) then
        return
    end
    RushDuel.SetFusionMaterialData(card, codes, min, max)
end
```
