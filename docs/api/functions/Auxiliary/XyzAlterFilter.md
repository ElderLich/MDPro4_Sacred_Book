# Auxiliary.XyzAlterFilter

## Signature

```lua
Auxiliary.XyzAlterFilter(Card c, function alterf, Card xyzc, Effect e, int tp, function|nil alterop) -> bool
```

## Description

Alternate Xyz Summon candidate filter. It checks alterf, Xyz Material legality, Extra Monster Zone availability, mandatory Xyz Materials, EFFECT_XYZ_MIN_COUNT, and optional alterop validation.

## Parameters

- `c` `Card`
- `alterf` `function`
- `xyzc` `Card`
- `e` `Effect`
- `tp` `int`
- `alterop` `function|nil`

## Returns

- `bool` - true if c is a valid alternate Xyz Material.

## Source

- [`Utilities/procedure.lua:466`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L466)

## Guided Examples

Learn how to use this function in context:

- [Xyz Procedure Guide](/learn/xyz-procedure)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.XyzAlterFilter`.
