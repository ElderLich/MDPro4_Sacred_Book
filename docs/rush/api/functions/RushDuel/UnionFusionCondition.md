# RushDuel.UnionFusionCondition

Alias: `RD.UnionFusionCondition`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.UnionFusionCondition(e, c)
```

## Description

Tests a Union Fusion from the Extra Deck using face-up materials anywhere on your field and the space they free. Rejects a face-up Pendulum Monster as the incoming Fusion Monster.

### Upstream source comment

```text
同盟融合术: 条件
```


## Source

[`Rush/Utilities/RDFusion.lua:328`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L328)

```lua
function RushDuel.UnionFusionCondition(e, c)
    if c == nil then
        return true
    end
    if c:IsType(TYPE_PENDULUM) and c:IsFaceup() then
        return false
    end
    local tp = c:GetControler()
    RushDuel.FusionExtraChecker = RushDuel.FusionCheckLocation(e)
    local mg = Duel.GetMatchingGroup(RushDuel.UnionFusionMaterialFilter, tp, LOCATION_ONFIELD, 0, c, c)
    local res = c:CheckFusionMaterial(mg, nil, tp)
    RushDuel.FusionExtraChecker = nil
    return res
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.EnableUnionFusion`](/rush/api/functions/RushDuel/EnableUnionFusion).

```lua
e:SetCondition(RushDuel.UnionFusionCondition)
```

[Read the call in RDFusion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L316)
