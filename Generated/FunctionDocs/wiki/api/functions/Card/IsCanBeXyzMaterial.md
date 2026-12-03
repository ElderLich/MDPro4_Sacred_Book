# Card.IsCanBeXyzMaterial

## Signature

```lua
Card.IsCanBeXyzMaterial(Card c, [Card|nil sc]) -> bool
```

## Description

Checks whether c can be used as Xyz Material, optionally for sc.
The core rejects Tokens, cards whose Xyz-material type is not a monster, cards with STATUS_FORBIDDEN, and applicable EFFECT_CANNOT_BE_XYZ_MATERIAL effects.

## Parameters

- `c` `Card`
- `sc` `Card|nil` optional

## Returns

- `bool`

## Source

- [`libcard.cpp:3700`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3700)
- [`Define/def.lua:1701`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1701)
