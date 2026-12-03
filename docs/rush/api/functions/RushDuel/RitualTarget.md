# RushDuel.RitualTarget

Alias: `RD.RitualTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RitualTarget(card, type, matfilter, spfilter, exfilter, s_range, o_range, mat_check, including_self, self_leave, pos, action)
```

## Description

Builds the activation callback. Its feasibility check applies the card's ritual_mat_filter and any material-count bounds stored on a flagged effect. On activation it calls the optional action and announces an Extra Deck Special Summon.

### Upstream source comment

```text
仪式召唤 - 目标
```


## Source

[`Rush/Utilities/RDRitual.lua:347`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L347)

::: details Read the full Lua implementation

```lua
function RushDuel.RitualTarget(card, type, matfilter, spfilter, exfilter, s_range, o_range, mat_check, including_self, self_leave, pos, action)
    return function(e, tp, eg, ep, ev, re, r, rp, chk)
        if chk == 0 then
            if e:IsHasProperty(EFFECT_FLAG_SPSUM_PARAM) then
                local min, max = e:GetLabel()
                RushDuel.MinRitualMaterialCount = min
                RushDuel.MaxRitualMaterialCount = max
            end
            RushDuel.RitualExtraMaterialFilter = card.ritual_mat_filter
            local res = RushDuel.IsCanRitualSummon(e, tp, pos, type, matfilter, spfilter, exfilter, s_range, o_range, mat_check, including_self, self_leave, nil)
            RushDuel.RitualExtraMaterialFilter = nil
            RushDuel.MinRitualMaterialCount = nil
            RushDuel.MaxRitualMaterialCount = nil
            return res
        end
        if action ~= nil then
            action(e, tp, eg, ep, ev, re, r, rp)
        end
        Duel.SetOperationInfo(0, CATEGORY_SPECIAL_SUMMON, nil, 1, tp, LOCATION_EXTRA)
    end
end
```

:::

## Used By

The Rush library uses this helper inside [`RushDuel.CreateRitualEffect`](/rush/api/functions/RushDuel/CreateRitualEffect).

```lua
e:SetTarget(RushDuel.RitualTarget(card, type, matfilter, spfilter, exfilter, self_range, opponent_range, mat_check, include, leave, pos, target_action))
```

[Read the call in RDRitual.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L54)
