# Duel.SpecialSummonRule

## Signature

```lua
Duel.SpecialSummonRule(int player, Card c, [int sumtype]) -> void
```

## Description

Performs a rule Special Summon of c for player with optional summon type sumtype, unless the core is in effect damage step processing.
Most ordinary card scripts register an EFFECT_SPSUMMON_PROC instead of calling this directly. Prefer the established procedure helpers unless a local script pattern specifically needs this core entry point.

## Parameters

- `player` `int` - Player performing the rule Special Summon.
- `c` `Card` - Card to Special Summon by rule.
- `sumtype` `int` optional - Summon type value recorded for the rule Summon; default: 0.

## Source

- [`libduel.cpp:4870`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4870)
- [`Define/def.lua:1999`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1999)

## Guided Examples

Learn how to use this function in context:

- [Special Summon-Only Monster Guide](/learn/special-summon-only-monsters)

## Used By

The Standard card-script index contains no direct reference to `Duel.SpecialSummonRule`.
