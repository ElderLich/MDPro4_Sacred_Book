# RushDuel.CheckFusionMaterialsStep

Alias: `RD.CheckFusionMaterialsStep`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CheckFusionMaterialsStep(c, mg, sg, fc, sub, fun1, fun2, ...)
```

## Description

Recursive predicate used by CheckFusionMaterials. Tries the candidate for the current material, excludes chosen cards from later slots, and consumes the substitute allowance when that candidate needs it.


## Source

[`Rush/Utilities/RDFunction.lua:234`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L234)

```lua
function RushDuel.CheckFusionMaterialsStep(c, mg, sg, fc, sub, fun1, fun2, ...)
    if fun2 then
        sg:AddCard(c)
        local res = false
        if fun1(c, fc, false, mg, sg) then
            res = mg:IsExists(RushDuel.CheckFusionMaterialsStep, 1, sg, mg, sg, fc, sub, fun2, ...)
        elseif sub and fun1(c,fc,true,mg,sg) then
            res = mg:IsExists(RushDuel.CheckFusionMaterialsStep, 1, sg, mg, sg, fc, false, fun2, ...)
        end
        sg:RemoveCard(c)
        return res
    else
        return fun1(c, fc, sub, mg, sg)
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.CheckFusionMaterials`](/rush/api/functions/RushDuel/CheckFusionMaterials).

```lua
return group:IsExists(RushDuel.CheckFusionMaterialsStep, 1, nil, group, sg, fc, sub, table.unpack(funcs))
```

[Read the call in RDFunction.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L232)
