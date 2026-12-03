# RushDuel.RitualSpecialSummonFilter

Alias: `RD.RitualSpecialSummonFilter`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RitualSpecialSummonFilter(c, e, tp, pos, type, mat, f, gc, chkf, filter)
```

## Description

Tests a Ritual Monster's filters, positive Level or ATK threshold, summon position and legal material group. Applies the current effect's extra material filter for this candidate and enforces any required material.

### Upstream source comment

```text
仪式召唤 - 仪式召唤的怪兽过滤
```


## Source

[`Rush/Utilities/RDRitual.lua:133`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L133)

```lua
function RushDuel.RitualSpecialSummonFilter(c, e, tp, pos, type, mat, f, gc, chkf, filter)
    RushDuel.CurrentRitualEffect = e
    local mg = mat
    if RushDuel.RitualExtraMaterialFilter then
        mg = mg:Filter(RushDuel.RitualExtraMaterialFilter, nil, e, tp, c, mg)
    end
    local res = c:GetType() & 0x81 == 0x81 and (not filter or filter(c, e, tp, mg, f, chkf)) and (not f or f(c))
        and RushDuel.GetRitualTypeValue(c, type) > 0
        and c:IsCanBeSpecialSummoned(e, SUMMON_TYPE_RITUAL, tp, false, false, pos)
        and RushDuel.CheckRitualMaterial(tp, c, type, mg, gc)
    RushDuel.CurrentRitualEffect = nil
    return res
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.GetRitualSummonData`](/rush/api/functions/RushDuel/GetRitualSummonData).

```lua
local sg = Duel.GetMatchingGroup(RushDuel.RitualSpecialSummonFilter, tp, LOCATION_EXTRA, 0, nil, e, tp, pos, type, mg, nil, gc, chkf, spfilter)
```

[Read the call in RDRitual.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L240)

Also used by [`RushDuel.CanRitualSummonWithMaterial`](/rush/api/functions/RushDuel/CanRitualSummonWithMaterial).
