# Auxiliary.Xyz2XMaterialGoal

## Signature

```lua
Auxiliary.Xyz2XMaterialGoal(Group g, int tp, Card xyzc, int minc) -> bool
```

## Description

Final group check for Xyz Summons that may use EFFECT_DOUBLE_XMATERIAL. It validates Extra Monster Zone availability, EFFECT_XYZ_MIN_COUNT, and whether double-material effects cover minc.

## Parameters

- `g` `Group`
- `tp` `int`
- `xyzc` `Card`
- `minc` `int`

## Returns

- `bool` - true if g satisfies the double-material Xyz requirements.

## Source

- [`Utilities/procedure.lua:535`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L535)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.Xyz2XMaterialGoal`.
