# Card.IsNonAttribute

## Signature

```lua
Card.IsNonAttribute(Card c, int attribute) -> bool
```

## Description

Checks whether c has any Attribute other than attribute.
For example, if a monster is both DARK and WIND, IsAttribute(DARK) is true, but IsNonAttribute(DARK) is also true.

## Parameters

- `c` `Card`
- `attribute` `int`

## Returns

- `bool`

## Source

- [`libcard.cpp:3555`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3555)
- [`Define/def.lua:767`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L767)
