# Duel.SelectSynchroMaterial

## Signature

```lua
Duel.SelectSynchroMaterial(int player, Card c, [function|nil f1], [function|nil f2], int min, int max, [Card|nil smat], [Group|nil mg]) -> Group|nil
```

## Description

Lets player select Synchro Materials for c and returns the selected Group.
f1 filters the Tuner material, f2 filters non-Tuner materials, min and max restrict the non-Tuner count, smat forces a required material, and mg supplies an optional material pool.

## Parameters

- `player` `int`
- `c` `Card`
- `f1` `function|nil` optional
- `f2` `function|nil` optional
- `min` `int`
- `max` `int`
- `smat` `Card|nil` optional
- `mg` `Group|nil` optional

## Returns

- `Group|nil`

## Source

- [`libduel.cpp:4997`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4997)
- [`Define/def.lua:2961`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2961)

## Guided Examples

Learn how to use this function in context:

- [Synchro Procedure Guide](/learn/synchro-procedure)

## Used By

The Standard card-script index contains no direct reference to `Duel.SelectSynchroMaterial`.
