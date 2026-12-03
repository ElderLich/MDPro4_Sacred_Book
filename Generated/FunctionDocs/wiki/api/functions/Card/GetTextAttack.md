# Card.GetTextAttack

## Signature

```lua
Card.GetTextAttack(Card c) -> int
```

## Description

Returns the ATK value recorded in c's card data.
This is the printed/database value, not the current ATK. Unlike Card.GetAttack, the binding does not clamp unknown ATK to 0, except cards marked STATUS_NO_LEVEL return 0.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3496`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3496)
- [`Define/def.lua:413`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L413)
