# RushDuel.RitualOperation

Alias: `RD.RitualOperation`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RitualOperation(card, type, matfilter, spfilter, exfilter, s_range, o_range, mat_check, mat_move, including_self, self_leave, pos, action, limit)
```

## Description

Builds the resolution callback that reapplies the card's material restrictions and selects a legal Ritual route. After a summon it gives action the materials followed by the monster. Clears the active checks and runs limit even if no route was available.

### Upstream source comment

```text
仪式召唤 - 处理
```


## Source

[`Rush/Utilities/RDRitual.lua:369`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L369)

::: details Read the full Lua implementation

```lua
function RushDuel.RitualOperation(card, type, matfilter, spfilter, exfilter, s_range, o_range, mat_check, mat_move, including_self, self_leave, pos, action, limit)
    return function(e, tp, eg, ep, ev, re, r, rp)
        if e:IsHasProperty(EFFECT_FLAG_SPSUM_PARAM) then
            local min, max = e:GetLabel()
            RushDuel.MinRitualMaterialCount = min
            RushDuel.MaxRitualMaterialCount = max
        end
        RushDuel.RitualExtraMaterialFilter = card.ritual_mat_filter
        RushDuel.RitualExtraChecker = RushDuel.RitualCheckLocation(e, self_leave, mat_check)
        local ritualable, list, chkf, gc = RushDuel.GetRitualSummonData(e, tp, pos, type, matfilter, spfilter, exfilter, s_range, o_range, including_self, self_leave, nil, e)
        if ritualable then
            local fc, mat = RushDuel.ExecuteRitualSummon(e, tp, pos, type, list, chkf, gc, mat_move)
            if action ~= nil then
                action(e, tp, eg, ep, ev, re, r, rp, mat, fc)
            end
        end
        RushDuel.RitualExtraMaterialFilter = nil
        RushDuel.RitualExtraChecker = nil
        RushDuel.MinRitualMaterialCount = nil
        RushDuel.MaxRitualMaterialCount = nil
        if limit ~= nil then
            limit(e, tp, eg, ep, ev, re, r, rp)
        end
    end
end
```

:::

## Used By

The Rush library uses this helper inside [`RushDuel.CreateRitualEffect`](/rush/api/functions/RushDuel/CreateRitualEffect).

```lua
e:SetOperation(RushDuel.RitualOperation(card, type, matfilter, spfilter, exfilter, self_range, opponent_range, mat_check, move, include, leave, pos, operation_action, limit_action))
```

[Read the call in RDRitual.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L55)
