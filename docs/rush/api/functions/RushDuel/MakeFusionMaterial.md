# RushDuel.MakeFusionMaterial

Alias: `RD.MakeFusionMaterial`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.MakeFusionMaterial(card, ...)
```

## Description

Returns the list of named card codes followed by the list of material-slot predicates. Each number creates a named slot, each function a conditional slot, and each table a single slot with alternatives.

### Upstream source comment

```text
生成融合素材
```


## Source

[`Rush/Utilities/RDFusion.lua:60`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L60)

```lua
function RushDuel.MakeFusionMaterial(card, ...)
    local codes = {}
    local funcs = {}
    for _, val in ipairs {...} do
        local val_type = type(val)
        if val_type == "number" then
            RushDuel.AddCodeFusionMaterial(codes, funcs, val)
        elseif val_type == "function" then
            RushDuel.AddFuncFusionMaterial(codes, funcs, val)
        elseif val_type == "table" then
            RushDuel.AddMixFusionMaterial(codes, funcs, val)
        end
    end
    return codes, funcs
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddFusionProcedure`](/rush/api/functions/RushDuel/AddFusionProcedure).

```lua
local codes, funcs = RushDuel.MakeFusionMaterial(card, table.unpack(vals))
```

[Read the call in RDFusion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L31)

Also used by [`RushDuel.AddFusionProcedureRep`](/rush/api/functions/RushDuel/AddFusionProcedureRep).
