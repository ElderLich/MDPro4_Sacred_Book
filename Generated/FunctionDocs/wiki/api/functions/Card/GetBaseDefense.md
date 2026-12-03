# Card.GetBaseDefense

## Signature

```lua
Card.GetBaseDefense(Card c) -> int
```

## Description

Returns c's current base DEF. Unknown or negative base DEF values are clamped to 0 by this binding.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3498`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3498)
- [`Define/def.lua:423`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L423)
