# RushDuel.UnionFusionTarget

Alias: `RD.UnionFusionTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.UnionFusionTarget(e, tp, eg, ep, ev, re, r, rp, chk, c)
```

## Description

Selects eligible face-up materials across your field, accounting for the Extra Deck zone they free. Stores the nonempty Group on the effect and returns true, or returns false for an empty selection.

### Upstream source comment

```text
同盟融合术: 对象
```


## Source

[`Rush/Utilities/RDFusion.lua:343`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L343)

```lua
function RushDuel.UnionFusionTarget(e, tp, eg, ep, ev, re, r, rp, chk, c)
    RushDuel.FusionExtraChecker = RushDuel.FusionCheckLocation(e)
    local mg = Duel.GetMatchingGroup(RushDuel.UnionFusionMaterialFilter, tp, LOCATION_ONFIELD, 0, c, c)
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

The Rush library uses this helper inside [`RushDuel.EnableUnionFusion`](/rush/api/functions/RushDuel/EnableUnionFusion).

```lua
e:SetTarget(RushDuel.UnionFusionTarget)
```

[Read the call in RDFusion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L317)
