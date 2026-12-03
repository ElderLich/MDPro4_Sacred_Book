# Card.GetCounter

## Signature

```lua
Card.GetCounter(Card c, int countertype) -> int
```

## Description

Returns counters on c for countertype.
When countertype is 0, this core returns the number of different counter types currently present on c, not the total number of all counters.

## Parameters

- `c` `Card`
- `countertype` `int`

## Returns

- `int`

## Source

- [`libcard.cpp:3688`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3688)
- [`Define/def.lua:1613`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1613)
