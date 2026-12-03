# RushDuel.FusionCheckLocation

Alias: `RD.FusionCheckLocation`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FusionCheckLocation(e, self_leave, extra)
```

## Description

Builds the material-group check for an available Extra Deck summon zone after the materials leave. self_leave also counts the effect's handler as leaving. An optional extra(tp, group, monster, chkf) must pass even when PLAYER_NONE skips the zone check.

### Upstream source comment

```text
判断条件: 怪兽区域判断
```


## Source

[`Rush/Utilities/RDFusion.lua:512`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L512)

```lua
function RushDuel.FusionCheckLocation(e, self_leave, extra)
    return function(sg, tp, fc, chkf)
        if extra and not extra(tp, sg, fc, chkf) then
            return false
        elseif chkf == PLAYER_NONE then
            return true
        elseif self_leave then
            local mg = Group.FromCards(e:GetHandler())
            mg:Merge(sg)
            return Duel.GetLocationCountFromEx(tp, tp, mg, fc) > 0
        else
            return Duel.GetLocationCountFromEx(tp, tp, sg, fc) > 0
        end
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.ContactFusionCondition`](/rush/api/functions/RushDuel/ContactFusionCondition).

```lua
RushDuel.FusionExtraChecker = RushDuel.FusionCheckLocation(e)
```

[Read the call in RDFusion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L280)

Also used by [`RushDuel.ContactFusionTarget`](/rush/api/functions/RushDuel/ContactFusionTarget), [`RushDuel.UnionFusionCondition`](/rush/api/functions/RushDuel/UnionFusionCondition), [`RushDuel.UnionFusionTarget`](/rush/api/functions/RushDuel/UnionFusionTarget), [`RushDuel.IsCanFusionSummon`](/rush/api/functions/RushDuel/IsCanFusionSummon), [`RushDuel.FusionOperation`](/rush/api/functions/RushDuel/FusionOperation), [`RushDuel.FusionSummon`](/rush/api/functions/RushDuel/FusionSummon), [`RushDuel.CanFusionSummon`](/rush/api/functions/RushDuel/CanFusionSummon).
