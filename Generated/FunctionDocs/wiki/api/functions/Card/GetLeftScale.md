# Card.GetLeftScale

## Signature

```lua
Card.GetLeftScale(Card c) -> int
```

## Description

Returns c's current left Pendulum Scale value.
While c is in a Pendulum Zone, the core applies EFFECT_UPDATE_LSCALE and EFFECT_CHANGE_LSCALE modifiers. Outside a Pendulum Zone, it returns the card-data left scale.

## Parameters

- `c` `Card`

## Returns

- `int` - Current left Pendulum Scale value.

## Source

- [`libcard.cpp:3467`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3467)
- [`Define/def.lua:246`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L246)
