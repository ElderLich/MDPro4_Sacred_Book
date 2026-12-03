# Card.GetTunerLimit

## Signature

```lua
Card.GetTunerLimit(Card c) -> Effect,function|nil,int|nil,int,int
```

## Description

Returns the tuner-material-limit effect affecting c, that effect's target function or nil, its value or nil, and the allowed minimum and maximum counts; if no such effect applies, no values are returned.

## Parameters

- `c` `Card`

## Returns

- `Effect` - The tuner-material-limit effect.
- `function|nil` - The effect target function, if any.
- `int|nil` - The effect value, if any.
- `int` - Minimum allowed material count.
- `int` - Maximum allowed material count.

## Source

- [`libcard.cpp:3604`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3604)
- [`Define/def.lua:1057`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1057)

## Used By

The Standard card-script index contains no direct reference to `Card.GetTunerLimit`.
