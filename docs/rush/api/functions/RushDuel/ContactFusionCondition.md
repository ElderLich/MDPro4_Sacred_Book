# RushDuel.ContactFusionCondition

Alias: `RD.ContactFusionCondition`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ContactFusionCondition(e, c)
```

## Description

Checks a Contact Fusion from the Extra Deck using face-up materials in your Monster Zones. Accounts for the space their departure frees and rejects a face-up Pendulum Monster as the incoming Fusion Monster.

### Upstream source comment

```text
接触融合术: 条件
```


## Source

[`Rush/Utilities/RDFusion.lua:272`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L272)

```lua
function RushDuel.ContactFusionCondition(e, c)
    if c == nil then
        return true
    end
    if c:IsType(TYPE_PENDULUM) and c:IsFaceup() then
        return false
    end
    local tp = c:GetControler()
    RushDuel.FusionExtraChecker = RushDuel.FusionCheckLocation(e)
    local mg = Duel.GetMatchingGroup(RushDuel.ContactFusionMaterialFilter, tp, LOCATION_MZONE, 0, c, c)
    local res = c:CheckFusionMaterial(mg, nil, tp)
    RushDuel.FusionExtraChecker = nil
    return res
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.EnableContactFusion`](/rush/api/functions/RushDuel/EnableContactFusion).

```lua
e:SetCondition(RushDuel.ContactFusionCondition)
```

[Read the call in RDFusion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L260)
