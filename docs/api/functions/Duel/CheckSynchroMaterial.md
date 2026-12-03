# Duel.CheckSynchroMaterial

## Signature

```lua
Duel.CheckSynchroMaterial(Card c, [function|nil f1], [function|nil f2], int min, int max, [Card|nil smat], [Group|nil mg]) -> bool
```

## Description

Checks whether scard has a legal Synchro Material selection with optional tuner/non-tuner filters, count limits, required Synchro Material, and material group.

## Parameters

- `c` `Card`
- `f1` `function|nil` optional
- `f2` `function|nil` optional
- `min` `int`
- `max` `int`
- `smat` `Card|nil` optional
- `mg` `Group|nil` optional

## Returns

- `bool`

## Source

- [`libduel.cpp:4998`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4998)
- [`Define/def.lua:2974`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2974)

## Guided Examples

Learn how to use this function in context:

- [Synchro Procedure Guide](/learn/synchro-procedure)

## Used By

The Standard card-script index contains no direct reference to `Duel.CheckSynchroMaterial`.
