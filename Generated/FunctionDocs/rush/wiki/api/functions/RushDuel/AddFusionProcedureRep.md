# RushDuel.AddFusionProcedureRep

Alias: `RD.AddFusionProcedureRep`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AddFusionProcedureRep(card, sub, insf, func, min, max, ...)
```

## Description

Registers and returns a Fusion Material effect with the supplied fixed slots plus min to max cards matching func. Records the named materials and total material-count range. Skips registration while copying effects.

### Upstream source comment

```text
添加融合手续: 指定条件, 不固定数量
```


## Source

[`Rush/Utilities/RDFusion.lua:37`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L37)

```lua
function RushDuel.AddFusionProcedureRep(card, sub, insf, func, min, max, ...)
    if card:IsStatus(STATUS_COPYING_EFFECT) then
        return
    end
    local vals = {...}
    -- 融合素材
    local codes, funcs = RushDuel.MakeFusionMaterial(card, table.unpack(vals))
    RushDuel.SetFusionMaterialData(card, codes, #funcs + min, #funcs + max)
    return RushDuel.CreateFusionProcedure(card, sub, insf, funcs, func, min, max, nil)
end
```
