# RushDuel.FusionProcedureMaterialFilter

Alias: `RD.FusionProcedureMaterialFilter`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FusionProcedureMaterialFilter(c, fc, sub, funcs, rep)
```

## Description

Returns true if c can serve as Fusion Material for fc and satisfies at least one fixed-slot predicate or the repeatable material predicate.

### Upstream source comment

```text
融合手续 - 素材过滤
```


## Source

[`Rush/Utilities/RDFusion.lua:147`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L147)

```lua
function RushDuel.FusionProcedureMaterialFilter(c, fc, sub, funcs, rep)
    if not c:IsCanBeFusionMaterial(fc, SUMMON_TYPE_FUSION) then
        return false
    end
    for _, func in ipairs(funcs) do
        if func(c, fc, sub) then
            return true
        end
    end
    if rep and rep(c, fc, sub) then
        return true
    end
    return false
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.FusionProcedureCondition`](/rush/api/functions/RushDuel/FusionProcedureCondition).

```lua
local mg = g:Filter(RushDuel.FusionProcedureMaterialFilter, c, c, sub, funcs, rep)
```

[Read the call in RDFusion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L169)

Also used by [`RushDuel.FusionProcedureOperation`](/rush/api/functions/RushDuel/FusionProcedureOperation).
