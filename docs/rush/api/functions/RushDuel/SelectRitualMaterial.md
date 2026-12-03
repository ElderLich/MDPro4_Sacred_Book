# RushDuel.SelectRitualMaterial

Alias: `RD.SelectRitualMaterial`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SelectRitualMaterial(tp, rc, type, mat, gc)
```

## Description

Prompts the player to select a legal Ritual Material group within the active count bounds. Enforces the same partial and complete group checks as the feasibility test. Returns the chosen Group or nil on cancellation.

### Upstream source comment

```text
仪式召唤 - 选择仪式素材
```


## Source

[`Rush/Utilities/RDRitual.lua:166`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L166)

```lua
function RushDuel.SelectRitualMaterial(tp, rc, type, mat, gc)
    local mg, max = RushDuel.GetRitualMaterial(tp, rc, type, mat)
    Auxiliary.GCheckAdditional = RushDuel.RitualCheckAdditional(rc, type)
    local minc = RushDuel.MinRitualMaterialCount or 1
    local maxc = RushDuel.MaxRitualMaterialCount or max
    local sg = RushDuel.Select(HINTMSG_RITUAL_MATERIAL, tp, mg, RushDuel.RitualChecker, true, minc, maxc, rc, tp, type, gc)
    Auxiliary.GCheckAdditional = nil
    return sg
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.ExecuteRitualSummon`](/rush/api/functions/RushDuel/ExecuteRitualSummon).

```lua
local mat = RushDuel.SelectRitualMaterial(tp, rc, type, mg, gc)
```

[Read the call in RDRitual.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L299)
