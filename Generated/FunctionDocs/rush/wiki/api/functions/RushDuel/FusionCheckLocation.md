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
