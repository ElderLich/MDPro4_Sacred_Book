# RushDuel.FusionProcedureCondition

Alias: `RD.FusionProcedureCondition`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FusionProcedureCondition(sub, insf, funcs, rep, min, max, checker)
```

## Description

Builds the Fusion Monster's material check. With a material pool, it checks slot eligibility, a required card if supplied, count-range overlap and whether a legal group exists. With no pool, it consults insf and the mandatory-material rule.

### Upstream source comment

```text
融合手续 - 条件
```


## Source

[`Rush/Utilities/RDFusion.lua:162`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L162)

::: details Read the full Lua implementation

```lua
function RushDuel.FusionProcedureCondition(sub, insf, funcs, rep, min, max, checker)
    return function(e, g, gc, chkfnf)
        local c = e:GetHandler()
        local tp = c:GetControler()
        if g == nil then
            return insf and Auxiliary.MustMaterialCheck(nil, tp, EFFECT_MUST_BE_FMATERIAL)
        end
        local mg = g:Filter(RushDuel.FusionProcedureMaterialFilter, c, c, sub, funcs, rep)
        if gc then
            if not mg:IsContains(gc) then
                return false
            end
            Duel.SetSelectedCard(gc)
        end
        local minc, maxc = #funcs + min, #funcs + max
        if RushDuel.MinFusionMaterialCount ~= nil and maxc < RushDuel.MinFusionMaterialCount then
            return false
        end
        if RushDuel.MaxFusionMaterialCount ~= nil and minc > RushDuel.MaxFusionMaterialCount then
            return false
        end
        return mg:CheckSubGroup(RushDuel.FusionProcedureMaterialChecker, minc, maxc, tp, c, chkfnf, sub, funcs, rep, checker)
    end
end
```

:::

## Used By

The Rush library uses this helper inside [`RushDuel.CreateFusionProcedure`](/rush/api/functions/RushDuel/CreateFusionProcedure).

```lua
e:SetCondition(RushDuel.FusionProcedureCondition(sub, insf, funcs, rep, min, max, checker))
```

[Read the call in RDFusion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L141)
