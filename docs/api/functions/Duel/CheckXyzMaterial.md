# Duel.CheckXyzMaterial

## Signature

```lua
Duel.CheckXyzMaterial(Card scard, function|nil f, int lv, int minc, int maxc, [Group|nil materials]) -> bool
```

## Description

Checks whether scard has a legal Xyz Material selection for material Xyz Level lv, material count range, optional filter, and optional material group.
This is the boolean check used by Xyz procedure targets. It does not select or move cards.

## Parameters

- `scard` `Card` - Xyz Monster whose material procedure is checked.
- `f` `function|nil` - Optional per-material filter.
- `lv` `int` - Required material Xyz Level.
- `minc` `int` - Minimum material count.
- `maxc` `int` - Maximum material count.
- `materials` `Group|nil` optional - Optional candidate material group. When omitted, procedure code usually supplies the player's Monster Zone group.

## Returns

- `bool` - true if a legal Xyz Material selection exists.

## Source

- [`libduel.cpp:5016`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5016)
- [`Define/def.lua:3103`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3103)

## Guided Examples

Learn how to use this function in context:

- [Xyz Procedure Guide](/learn/xyz-procedure)

## Used By

The Standard card-script index contains no direct reference to `Duel.CheckXyzMaterial`.
