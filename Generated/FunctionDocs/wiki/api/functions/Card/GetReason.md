# Card.GetReason

## Signature

```lua
Card.GetReason(Card c) -> int
```

## Description

Returns c's current reason bitmask/value.
This is the reason recorded in c's current state, such as REASON_EFFECT, REASON_COST, or REASON_BATTLE; it is not limited to position changes.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3514`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3514)
- [`Define/def.lua:499`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L499)
