# RushDuel.AddCodeFusionMaterial

Alias: `RD.AddCodeFusionMaterial`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AddCodeFusionMaterial(codes, funcs, code)
```

## Description

Appends the named code to codes and a matcher to funcs. A candidate satisfies that slot if it has the required Fusion name or substitution is enabled and it can substitute for this Fusion Monster.

### Upstream source comment

```text
融合素材 - 卡名
```


## Source

[`Rush/Utilities/RDFusion.lua:76`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L76)

```lua
function RushDuel.AddCodeFusionMaterial(codes, funcs, code)
    table.insert(codes, code)
    table.insert(funcs, function(c, fc, sub, mg, sg)
        return c:IsFusionCode(code) or (sub and c:CheckFusionSubstitute(fc))
    end)
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.MakeFusionMaterial`](/rush/api/functions/RushDuel/MakeFusionMaterial).

```lua
RushDuel.AddCodeFusionMaterial(codes, funcs, val)
```

[Read the call in RDFusion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L66)

Also used by [`RushDuel.AddMixFusionMaterial`](/rush/api/functions/RushDuel/AddMixFusionMaterial).
