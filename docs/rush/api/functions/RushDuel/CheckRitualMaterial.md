# RushDuel.CheckRitualMaterial

Alias: `RD.CheckRitualMaterial`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CheckRitualMaterial(tp, rc, type, mat, gc)
```

## Description

Returns whether the pool contains a group satisfying the Ritual total, any required card and the active material-count bounds. Applies the partial-group check during the search.

### Upstream source comment

```text
仪式召唤 - 检测仪式素材
```


## Source

[`Rush/Utilities/RDRitual.lua:156`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L156)

```lua
function RushDuel.CheckRitualMaterial(tp, rc, type, mat, gc)
    local mg, max = RushDuel.GetRitualMaterial(tp, rc, type, mat)
    Auxiliary.GCheckAdditional = RushDuel.RitualCheckAdditional(rc, type)
    local minc = RushDuel.MinRitualMaterialCount or 1
    local maxc = RushDuel.MaxRitualMaterialCount or max
    local res = mg:CheckSubGroup(RushDuel.RitualChecker, minc, maxc, rc, tp, type, gc)
    Auxiliary.GCheckAdditional = nil
    return res
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.RitualSpecialSummonFilter`](/rush/api/functions/RushDuel/RitualSpecialSummonFilter).

```lua
and RushDuel.CheckRitualMaterial(tp, c, type, mg, gc)
```

[Read the call in RDRitual.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L142)
