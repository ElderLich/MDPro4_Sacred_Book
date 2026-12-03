# RushDuel.RitualSummon

Alias: `RD.RitualSummon`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RitualSummon(any type, any matfilter, any spfilter, any exfilter, any s_range, any o_range, any mat_check, any mat_move, any e, any tp, int pos, any break_effect, any including_self, any self_leave) -> Card|nil
```

## Description

Performs a Rush Ritual Summon during resolution when a legal material route exists. Pass the summon position after tp and supply the material movement callback.

## Parameters

- `pos` `int` — Allowed summon positions.

## Returns

- `Card|nil`: Chosen Ritual Monster, or nil when no route exists.

## Source

[`Rush/Utilities/RDRitual.lua:396`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L396)

::: details Read the full Lua implementation

```lua
function RushDuel.RitualSummon(type, matfilter, spfilter, exfilter, s_range, o_range, mat_check, mat_move, e, tp, pos, break_effect, including_self, self_leave)
    local include = including_self or false
    local leave = self_leave or false
    RushDuel.RitualExtraMaterialFilter = nil
    RushDuel.RitualExtraChecker = RushDuel.RitualCheckLocation(e, self_leave, mat_check)
    local ritualable, list, chkf, gc = RushDuel.GetRitualSummonData(e, tp, pos, type, matfilter, spfilter, exfilter, s_range, o_range, include, leave, nil, e)
    local rc = nil
    if ritualable then
        if break_effect then
            Duel.BreakEffect()
        end
        rc = RushDuel.ExecuteRitualSummon(e, tp, pos, type, list, chkf, gc, mat_move)
    end
    RushDuel.RitualExtraMaterialFilter = nil
    RushDuel.RitualExtraChecker = nil
    RushDuel.MinRitualMaterialCount = nil
    RushDuel.MaxRitualMaterialCount = nil
    return rc
end
```

:::

## Guided Examples

Learn how to use this function in context:

- [Rush Fusion And Ritual: Let The Player Choose](/learn/rush-fusion-ritual-choices)

## Used By

The Rush card-script index contains no direct reference to `RushDuel.RitualSummon`.
