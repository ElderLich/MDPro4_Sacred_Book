# RushDuel.GetRitualMaterial

Alias: `RD.GetRitualMaterial`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GetRitualMaterial(tp, rc, type, mat)
```

## Description

Returns a filtered material Group and its default maximum size. Excludes the Ritual Monster itself, checks material legality and its mat_filter, and caps the size at the smaller of the pool size and the required Level or ATK.

### Upstream source comment

```text
仪式召唤 - 获取可用的仪式素材
```


## Source

[`Rush/Utilities/RDRitual.lua:147`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L147)

```lua
function RushDuel.GetRitualMaterial(tp, rc, type, mat)
    local mg = mat:Filter(RushDuel.IsCanBeRitualMaterial, rc, rc)
    if rc.mat_filter then
        mg = mg:Filter(rc.mat_filter, rc, tp)
    end
    local max = math.min(#mg, RushDuel.GetRitualTypeValue(rc, type))
    return mg, max
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.CheckRitualMaterial`](/rush/api/functions/RushDuel/CheckRitualMaterial).

```lua
local mg, max = RushDuel.GetRitualMaterial(tp, rc, type, mat)
```

[Read the call in RDRitual.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L157)

Also used by [`RushDuel.SelectRitualMaterial`](/rush/api/functions/RushDuel/SelectRitualMaterial).
