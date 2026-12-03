# Card.IsTuner

## Signature

```lua
Card.IsTuner(Card c, Card scard) -> bool
```

## Description

Checks whether c is a Tuner monster for scard.
Besides TYPE_TUNER, this also checks effects that can make c be treated as a Tuner.

## Parameters

- `c` `Card`
- `scard` `Card`

## Returns

- `bool`

## Source

- [`libcard.cpp:3564`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3564)
- [`Define/def.lua:821`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L821)
