# Auxiliary.SynchroRequireSummonLimit

## Signature

```lua
Auxiliary.SynchroRequireSummonLimit(Effect e, Card c, int sump, int sumtype, int sumpos, int targetp, Effect|nil se) -> bool
```

## Description

Target callback for EFFECT_CANNOT_SPECIAL_SUMMON. It blocks a summon from the Extra Deck when the summon type lacks the Synchro Summon mask.

## Parameters

- `e` `Effect`
- `c` `Card`
- `sump` `int`
- `sumtype` `int`
- `sumpos` `int`
- `targetp` `int`
- `se` `Effect|nil`

## Returns

- `bool`

## Source

- `Utilities/procedure.lua:2318`

## Used By

Generated from the local `Scripts/` folder and `cards.cdb`.

No indexed local card script currently calls this function.

This can mean the function is unused in the current script set, is only called through an alias, or is available for future/manual scripts.
