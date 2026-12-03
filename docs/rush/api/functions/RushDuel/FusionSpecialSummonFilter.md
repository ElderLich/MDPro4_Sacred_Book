# RushDuel.FusionSpecialSummonFilter

Alias: `RD.FusionSpecialSummonFilter`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FusionSpecialSummonFilter(c, e, tp, pos, m, f, gc, chkf, filter)
```

## Description

Tests a candidate Fusion Monster against the supplied monster predicates, summon position and legal materials, including any required card. Temporarily installs the current effect's material-count limits during the check.

### Upstream source comment

```text
融合召唤 - 融合召唤的怪兽过滤
```


## Source

[`Rush/Utilities/RDFusion.lua:400`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L400)

```lua
function RushDuel.FusionSpecialSummonFilter(c, e, tp, pos, m, f, gc, chkf, filter)
    RushDuel.SetFusionEffectParameter(e)
    local res = c:IsType(TYPE_FUSION) and (not filter or filter(c, e, tp, m, f, chkf)) and (not f or f(c)) and c:IsCanBeSpecialSummoned(e, SUMMON_TYPE_FUSION, tp, false, false, pos) and
                    c:CheckFusionMaterial(m, gc, chkf)
    RushDuel.SetFusionEffectParameter()
    return res
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.GetFusionSummonData`](/rush/api/functions/RushDuel/GetFusionSummonData).

```lua
local sg = Duel.GetMatchingGroup(RushDuel.FusionSpecialSummonFilter, tp, LOCATION_EXTRA, 0, nil, e, tp, pos, mg, nil, gc, chkf, spfilter)
```

[Read the call in RDFusion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L431)
