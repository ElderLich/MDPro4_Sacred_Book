# RushDuel.GetRitualSummonData

Alias: `RD.GetRitualSummonData`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GetRitualSummonData(e, tp, pos, type, matfilter, spfilter, exfilter, s_range, o_range, including_self, self_leave, except, effect)
```

## Description

Returns a feasibility boolean, a list of legal routes, the checking player and any required handler. Each route groups its material-granting effect (nil for the normal route), its candidate materials and the Extra Deck Ritual Monsters they can summon.

### Upstream source comment

```text
仪式召唤 - 获取仪式素材与仪式怪兽
```


## Source

[`Rush/Utilities/RDRitual.lua:224`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L224)

::: details Read the full Lua implementation

```lua
function RushDuel.GetRitualSummonData(e, tp, pos, type, matfilter, spfilter, exfilter, s_range, o_range, including_self, self_leave, except, effect)
    local chkf = tp
    if except and self_leave then
        except:AddCard(e:GetHandler())
    elseif self_leave then
        except = e:GetHandler()
    end
    local mg = Duel.GetRitualMaterial(tp):Filter(RushDuel.RitualMaterialFilter, except, type, matfilter, effect)
    if s_range ~= 0 or o_range ~= 0 then
        local ext = Duel.GetMatchingGroup(Auxiliary.NecroValleyFilter(exfilter), tp, s_range, o_range, except, effect)
        mg:Merge(ext:Filter(RushDuel.RitualMaterialFilter, nil, type, nil, effect))
    end
    local gc = nil
    if including_self then
        gc = e:GetHandler()
    end
    local sg = Duel.GetMatchingGroup(RushDuel.RitualSpecialSummonFilter, tp, LOCATION_EXTRA, 0, nil, e, tp, pos, type, mg, nil, gc, chkf, spfilter)
    local list = {}
    local ritualable = false
    if #sg > 0 then
        table.insert(list, {nil, mg, sg})
        ritualable = true
    end
    local effects = {Duel.IsPlayerAffectedByEffect(tp, EFFECT_RITUAL_MATERIAL)}
    for _, effect in ipairs(effects) do
        local target = effect:GetTarget()
        local mg2 = target(effect, e, tp, mg)
        if #mg2 > 0 then
            local mf = effect:GetValue()
            local sg2 = Duel.GetMatchingGroup(RushDuel.RitualSpecialSummonFilter, tp, LOCATION_EXTRA, 0, nil, e, tp, pos, type, mg2, mf, gc, chkf, spfilter)
            if #sg2 > 0 then
                table.insert(list, {effect, mg2, sg2})
                ritualable = true
            end
        end
    end
    return ritualable, list, chkf, gc
end
```

:::

## Used By

The Rush library uses this helper inside [`RushDuel.IsCanRitualSummon`](/rush/api/functions/RushDuel/IsCanRitualSummon).

```lua
local ritualable = RushDuel.GetRitualSummonData(e, tp, pos, type, matfilter, spfilter, exfilter, s_range, o_range, including_self, self_leave, except)
```

[Read the call in RDRitual.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L342)

Also used by [`RushDuel.RitualOperation`](/rush/api/functions/RushDuel/RitualOperation), [`RushDuel.RitualSummon`](/rush/api/functions/RushDuel/RitualSummon), [`RushDuel.CanRitualSummon`](/rush/api/functions/RushDuel/CanRitualSummon).
