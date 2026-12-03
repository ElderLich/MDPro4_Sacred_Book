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

- [`Utilities/procedure.lua:2318`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L2318)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.SynchroRequireSummonLimit`.
