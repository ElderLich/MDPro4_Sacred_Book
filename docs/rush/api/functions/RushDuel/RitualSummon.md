# RushDuel.RitualSummon

Alias: `RD.RitualSummon`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RitualSummon(any type, any matfilter, any spfilter, any exfilter, any s_range, any o_range, any mat_check, any mat_move, any e, any tp, int pos, any break_effect, any including_self, any self_leave) -> Card|nil
```

## Description

Performs a Rush Ritual Summon during resolution when a legal material route exists. Pass the summon position after tp and supply the material movement callback.

## Parameters

- `type` `any`: Type and behavior are not yet reviewed; see the source.
- `matfilter` `any`: Type and behavior are not yet reviewed; see the source.
- `spfilter` `any`: Type and behavior are not yet reviewed; see the source.
- `exfilter` `any`: Type and behavior are not yet reviewed; see the source.
- `s_range` `any`: Type and behavior are not yet reviewed; see the source.
- `o_range` `any`: Type and behavior are not yet reviewed; see the source.
- `mat_check` `any`: Type and behavior are not yet reviewed; see the source.
- `mat_move` `any`: Type and behavior are not yet reviewed; see the source.
- `e` `any`: Type and behavior are not yet reviewed; see the source.
- `tp` `any`: Type and behavior are not yet reviewed; see the source.
- `pos` `int`: Allowed summon positions.
- `break_effect` `any`: Type and behavior are not yet reviewed; see the source.
- `including_self` `any`: Type and behavior are not yet reviewed; see the source.
- `self_leave` `any`: Type and behavior are not yet reviewed; see the source.

## Returns

- `Card|nil`: Chosen Ritual Monster, or nil when no route exists.

## Source

`Rush/Utilities/RDRitual.lua:396`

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

## Guided Examples

Learn how to use this function in context:

- [Rush Fusion And Ritual: Let The Player Choose](/learn/rush-fusion-ritual-choices)

## Used By

Generated from the local `Rush/Scripts/` folder and `rush_cards.cdb`.

No indexed local card script currently calls this function.

This can mean the function is unused in the current script set, is only called through an alias, or is available for future/manual scripts.
