# RushDuel.RitualCheckLocation

Alias: `RD.RitualCheckLocation`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RitualCheckLocation(e, self_leave, extra)
```

## Description

Builds the group predicate that checks space after the materials leave. self_leave also counts the handler's departure. It checks Extra Deck summon zones for an Extra Deck monster, ordinary Monster Zones otherwise, and applies any extra(tp, group, monster) predicate.

### Upstream source comment

```text
判断条件: 怪兽区域判断
```


## Source

[`Rush/Utilities/RDRitual.lua:321`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L321)

::: details Read the full Lua implementation

```lua
function RushDuel.RitualCheckLocation(e, self_leave, extra)
    return function(sg, tp, rc)
        local mg = nil
        if extra and not extra(tp, sg, rc) then
            return false
        elseif self_leave then
            mg = Group.FromCards(e:GetHandler())
            mg:Merge(sg)
        else
            mg = sg
        end
        if rc:IsLocation(LOCATION_EXTRA) then
            return Duel.GetLocationCountFromEx(tp, tp, mg, rc) > 0
        else
            return Duel.GetMZoneCount(tp, mg) > 0
        end
    end
end
```

:::

## Used By

The Rush library uses this helper inside [`RushDuel.IsCanRitualSummon`](/rush/api/functions/RushDuel/IsCanRitualSummon).

```lua
RushDuel.RitualExtraChecker = RushDuel.RitualCheckLocation(e, self_leave, mat_check)
```

[Read the call in RDRitual.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L341)

Also used by [`RushDuel.RitualOperation`](/rush/api/functions/RushDuel/RitualOperation), [`RushDuel.RitualSummon`](/rush/api/functions/RushDuel/RitualSummon), [`RushDuel.CanRitualSummon`](/rush/api/functions/RushDuel/CanRitualSummon), [`RushDuel.CanRitualSummonWithMaterial`](/rush/api/functions/RushDuel/CanRitualSummonWithMaterial).
