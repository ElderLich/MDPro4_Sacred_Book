# RushDuel.CheckFusionMaterials

Alias: `RD.CheckFusionMaterials`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CheckFusionMaterials(group, fc, sub, funcs)
```

## Description

Returns whether distinct cards from group can fill all material predicates in funcs for fc. Passing sub allows one material to qualify as a substitute.

### Upstream source comment

```text
检查融合素材 (多组素材使用)
```


## Source

[`Rush/Utilities/RDFunction.lua:227`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L227)

```lua
function RushDuel.CheckFusionMaterials(group, fc, sub, funcs)
    if #group < #funcs then
        return false
    end
    local sg = Group.CreateGroup()
    return group:IsExists(RushDuel.CheckFusionMaterialsStep, 1, nil, group, sg, fc, sub, table.unpack(funcs))
end
```
