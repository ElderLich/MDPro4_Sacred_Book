# RushDuel.AddFuncFusionMaterial

Alias: `RD.AddFuncFusionMaterial`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AddFuncFusionMaterial(codes, funcs, func)
```

## Description

Appends one material-slot matcher. It calls func(candidate, fusionMonster, allowSubstitute, pool, selected) and rejects candidates affected by effect 6205579 even if the predicate accepts them.

### Upstream source comment

```text
融合素材 - 条件
```


## Source

[`Rush/Utilities/RDFusion.lua:83`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L83)

```lua
function RushDuel.AddFuncFusionMaterial(codes, funcs, func)
    table.insert(funcs, function(c, fc, sub, mg, sg)
        return func(c, fc, sub, mg, sg) and not c:IsHasEffect(6205579)
    end)
end
```
