# Card.IsOriginalSetCard

## Signature

```lua
Card.IsOriginalSetCard(Card c, int setcode1, [int setcode2], [... int]) -> bool
```

## Description

Checks whether c's original set data matches any supplied set code.

## Parameters

- `c` `Card`
- `setcode1` `int`
- `setcode2` `int` optional
- `...` `int` optional

## Returns

- `bool`

## Source

- [`libcard.cpp:3447`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3447)
- [`Define/def.lua:147`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L147)
