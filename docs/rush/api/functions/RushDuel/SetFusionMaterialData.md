# RushDuel.SetFusionMaterialData

Alias: `RD.SetFusionMaterialData`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SetFusionMaterialData(card, codes, min, max)
```

## Description

Adds named material codes to the card's code list and records them as a lookup table. Initializes material_count to the supplied minimum and maximum if the script has not set it already.

### Upstream source comment

```text
设置融合素材数据
```


## Source

[`Rush/Utilities/RDFusion.lua:110`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L110)

::: details Read the full Lua implementation

```lua
function RushDuel.SetFusionMaterialData(card, codes, min, max)
    local mt = getmetatable(card)
    -- 卡名记述的素材
    if codes ~= nil then
        RushDuel.AddCodeList(card, codes)
        local mat = {}
        for _, code in ipairs(codes) do
            mat[code] = true
        end
        mt.material = mat
    end
    -- 素材的数量
    if mt.material_count == nil then
        mt.material_count = {min, max}
    end
end
```

:::

## Used By

The Rush library uses this helper inside [`RushDuel.AddFusionProcedure`](/rush/api/functions/RushDuel/AddFusionProcedure).

```lua
RushDuel.SetFusionMaterialData(card, codes, #funcs, #funcs)
```

[Read the call in RDFusion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L32)

Also used by [`RushDuel.AddFusionProcedureRep`](/rush/api/functions/RushDuel/AddFusionProcedureRep), [`RushDuel.SetFusionMaterial`](/rush/api/functions/RushDuel/SetFusionMaterial).
