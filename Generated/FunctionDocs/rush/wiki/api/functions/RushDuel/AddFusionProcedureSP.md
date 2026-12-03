# RushDuel.AddFusionProcedureSP

Alias: `RD.AddFusionProcedureSP`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AddFusionProcedureSP(card, sub, insf, matfilter, matcheck, min, max)
```

## Description

Registers and returns a Fusion Material effect for min to max cards matching matfilter, with matcheck evaluating the whole Group. Substitution and the material-less condition check default to enabled. Skips effect copying.

### Upstream source comment

```text
添加融合手续: 指定条件, 不固定数量
```


## Source

[`Rush/Utilities/RDFusion.lua:49`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L49)

```lua
function RushDuel.AddFusionProcedureSP(card, sub, insf, matfilter, matcheck, min, max)
    if card:IsStatus(STATUS_COPYING_EFFECT) then
        return
    end
    local insf = (insf ~= false)
    local sub = (sub ~= false)
    local funcs = {}
    return RushDuel.CreateFusionProcedure(card, sub, insf, funcs, matfilter, min, max, matcheck)
end
```
