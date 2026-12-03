# RushDuel.ContactFusionTarget

Alias: `RD.ContactFusionTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ContactFusionTarget(e, tp, eg, ep, ev, re, r, rp, chk, c)
```

## Description

Selects a legal Contact Fusion material group from your Monster Zones, accounting for the space they free. Saves a nonempty selection on the effect for its operation and returns success.

### Upstream source comment

```text
接触融合术: 对象
```


## Source

[`Rush/Utilities/RDFusion.lua:287`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L287)

```lua
function RushDuel.ContactFusionTarget(e, tp, eg, ep, ev, re, r, rp, chk, c)
    RushDuel.FusionExtraChecker = RushDuel.FusionCheckLocation(e)
    local mg = Duel.GetMatchingGroup(RushDuel.ContactFusionMaterialFilter, tp, LOCATION_MZONE, 0, c, c)
    local g = Duel.SelectFusionMaterial(tp, c, mg, nil, tp)
    RushDuel.FusionExtraChecker = nil
    if #g > 0 then
        g:KeepAlive()
        e:SetLabelObject(g)
        return true
    else
        return false
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.EnableContactFusion`](/rush/api/functions/RushDuel/EnableContactFusion).

```lua
e:SetTarget(RushDuel.ContactFusionTarget)
```

[Read the call in RDFusion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L261)
