# RushDuel.IsCanRitualSummon

Alias: `RD.IsCanRitualSummon`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanRitualSummon(any e, any tp, any pos, any type, any matfilter, any spfilter, any exfilter, any s_range, any o_range, any mat_check, any including_self, any self_leave, any except) -> bool
```

## Description

Checks whether a Ritual candidate and legal material selection exist, including the material-group and zone restriction. This predicate does not open the monster/material selection prompts.
Advanced helper used by CreateRitualEffect: pass explicit location masks and the remaining builder arguments. The factory normalizes optional inputs for ordinary card scripts; calling this lower-level function with omitted location arguments is not equivalent.

## Returns

- `bool`: Whether at least one supported summon route exists.

## Source

[`Rush/Utilities/RDRitual.lua:340`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L340)

```lua
function RushDuel.IsCanRitualSummon(e, tp, pos, type, matfilter, spfilter, exfilter, s_range, o_range, mat_check, including_self, self_leave, except)
    RushDuel.RitualExtraChecker = RushDuel.RitualCheckLocation(e, self_leave, mat_check)
    local ritualable = RushDuel.GetRitualSummonData(e, tp, pos, type, matfilter, spfilter, exfilter, s_range, o_range, including_self, self_leave, except)
    RushDuel.RitualExtraChecker = nil
    return ritualable
end
```

## Guided Examples

Learn how to use this function in context:

- [Rush Fusion And Ritual: Let The Player Choose](/learn/rush-fusion-ritual-choices)

## Used By

The Rush library uses this helper inside [`RushDuel.RitualTarget`](/rush/api/functions/RushDuel/RitualTarget).

```lua
local res = RushDuel.IsCanRitualSummon(e, tp, pos, type, matfilter, spfilter, exfilter, s_range, o_range, mat_check, including_self, self_leave, nil)
```

[Read the call in RDRitual.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L356)
