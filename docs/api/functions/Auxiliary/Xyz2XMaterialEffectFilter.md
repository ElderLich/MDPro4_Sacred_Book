# Auxiliary.Xyz2XMaterialEffectFilter

## Signature

```lua
Auxiliary.Xyz2XMaterialEffectFilter(Card c, Card xyzc, int lv, function|nil f, int tp, bool|nil checked) -> bool
```

## Description

Checks whether c has a valid EFFECT_DOUBLE_XMATERIAL effect for xyzc, optionally skipping the normal Xyz Material filter when checked is true.

## Parameters

- `c` `Card`
- `xyzc` `Card`
- `lv` `int`
- `f` `function|nil`
- `tp` `int`
- `checked` `bool|nil`

## Returns

- `bool` - true if c has a valid EFFECT_DOUBLE_XMATERIAL effect.

## Source

- [`Utilities/procedure.lua:527`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L527)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.Xyz2XMaterialEffectFilter`.
