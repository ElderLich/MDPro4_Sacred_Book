# Duel.SelectTunerMaterial

## Signature

```lua
Duel.SelectTunerMaterial(int player, Card c, Card tuner, [function|nil f1], [function|nil f2], int min, int max, [Group|nil mg]) -> Group|nil
```

## Description

Lets player select Synchro Materials for scard using the fixed tuner, optional filters, count limits, and optional material group.

## Parameters

- `player` `int`
- `c` `Card`
- `tuner` `Card`
- `f1` `function|nil` optional
- `f2` `function|nil` optional
- `min` `int`
- `max` `int`
- `mg` `Group|nil` optional

## Returns

- `Group|nil`

## Source

- [`libduel.cpp:4999`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4999)
- [`Define/def.lua:2987`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2987)

## Guided Examples

Learn how to use this function in context:

- [Synchro Procedure Guide](/learn/synchro-procedure)

## Used By

The Standard card-script index contains no direct reference to `Duel.SelectTunerMaterial`.
