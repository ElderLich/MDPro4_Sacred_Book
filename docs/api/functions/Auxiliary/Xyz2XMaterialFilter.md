# Auxiliary.Xyz2XMaterialFilter

## Signature

```lua
Auxiliary.Xyz2XMaterialFilter(Card c, Card xyzc, int lv, function|nil f) -> bool
```

## Description

Xyz Material filter for double-material handling; c must be face-up or public, usable as Xyz Material for xyzc, match lv, and satisfy f when provided.

## Parameters

- `c` `Card`
- `xyzc` `Card`
- `lv` `int`
- `f` `function|nil`

## Returns

- `bool` - true if c is valid Xyz Material for double-material handling.

## Source

- [`Utilities/procedure.lua:524`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L524)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.Xyz2XMaterialFilter`.
