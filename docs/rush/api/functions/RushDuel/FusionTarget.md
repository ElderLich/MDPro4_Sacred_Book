# RushDuel.FusionTarget

Alias: `RD.FusionTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FusionTarget(card, matfilter, spfilter, exfilter, s_range, o_range, mat_check, including_self, self_leave, pos, action)
```

## Description

Builds the activation callback. Its feasibility check applies the card's fusion_mat_filter. On activation it runs the optional action and announces one Special Summon from the Extra Deck.

### Upstream source comment

```text
融合召唤 - 目标
```


## Source

[`Rush/Utilities/RDFusion.lua:535`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L535)

```lua
function RushDuel.FusionTarget(card, matfilter, spfilter, exfilter, s_range, o_range, mat_check, including_self, self_leave, pos, action)
    return function(e, tp, eg, ep, ev, re, r, rp, chk)
        if chk == 0 then
            RushDuel.FusionExtraMaterialFilter = card.fusion_mat_filter
            local res = RushDuel.IsCanFusionSummon(e, tp, pos, matfilter, spfilter, exfilter, s_range, o_range, mat_check, including_self, self_leave, nil)
            RushDuel.FusionExtraMaterialFilter = nil
            return res
        end
        if action ~= nil then
            action(e, tp, eg, ep, ev, re, r, rp)
        end
        Duel.SetOperationInfo(0, CATEGORY_SPECIAL_SUMMON, nil, 1, tp, LOCATION_EXTRA)
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.CreateFusionEffect`](/rush/api/functions/RushDuel/CreateFusionEffect).

```lua
e:SetTarget(RushDuel.FusionTarget(card, matfilter, spfilter, exfilter, self_range, opponent_range, mat_check, include, leave, pos, target_action))
```

[Read the call in RDFusion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L373)
