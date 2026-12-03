# Card.GetRightScale

## Signature

```lua
Card.GetRightScale(Card c) -> int
```

## Description

Returns c's current right Pendulum Scale value.
While c is in a Pendulum Zone, the core applies EFFECT_UPDATE_RSCALE and EFFECT_CHANGE_RSCALE modifiers. Outside a Pendulum Zone, it returns the card-data right scale.

## Parameters

- `c` `Card`

## Returns

- `int` - Current right Pendulum Scale value.

## Source

- [`libcard.cpp:3469`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3469)
- [`Define/def.lua:256`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L256)
