# RushDuel.AddMixFusionMaterial

Alias: `RD.AddMixFusionMaterial`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AddMixFusionMaterial(codes, funcs, list)
```

## Description

Collects the numeric names and function predicates in list into a single alternative slot. Appends one matcher to funcs that accepts a candidate satisfying any alternative.

### Upstream source comment

```text
融合素材 - 混合
```


## Source

[`Rush/Utilities/RDFusion.lua:89`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L89)

::: details Read the full Lua implementation

```lua
function RushDuel.AddMixFusionMaterial(codes, funcs, list)
    local mixs = {}
    for _, val in ipairs(list) do
        local val_type = type(val)
        if val_type == "number" then
            RushDuel.AddCodeFusionMaterial(codes, mixs, val)
        elseif val_type == "function" then
            RushDuel.AddFuncFusionMaterial(codes, mixs, val)
        end
    end
    table.insert(funcs, function(c, fc, sub, mg, sg)
        for _, func in ipairs(mixs) do
            if func(c, fc, sub, mg, sg) then
                return true
            end
        end
        return false
    end)
end
```

:::

## Used By

The Rush library uses this helper inside [`RushDuel.MakeFusionMaterial`](/rush/api/functions/RushDuel/MakeFusionMaterial).

```lua
RushDuel.AddMixFusionMaterial(codes, funcs, val)
```

[Read the call in RDFusion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L70)
