# Card.IsFusionType

## Signature

```lua
Card.IsFusionType(Card c, int type) -> bool
```

## Description

Checks whether c's type while used as Fusion Material contains type.
For an original Monster Card in the Spell & Trap Zone, the core uses the card-data type while material checks are active; otherwise it uses c's current type.

## Parameters

- `c` `Card`
- `type` `int`

## Returns

- `bool`

## Source

- [`libcard.cpp:3541`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3541)
- [`Define/def.lua:669`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L669)
