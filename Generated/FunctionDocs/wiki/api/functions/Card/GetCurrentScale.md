# Card.GetCurrentScale

## Signature

```lua
Card.GetCurrentScale(Card c) -> int
```

## Description

Returns the Pendulum Scale c currently uses.
In a Pendulum Zone, this returns the left or right current scale according to c's zone sequence. Outside a Pendulum Zone, it returns c's printed left scale value.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3471`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3471)
- [`Define/def.lua:266`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L266)
