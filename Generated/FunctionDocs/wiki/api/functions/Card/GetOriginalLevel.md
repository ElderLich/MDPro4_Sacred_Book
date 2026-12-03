# Card.GetOriginalLevel

## Signature

```lua
Card.GetOriginalLevel(Card c) -> int
```

## Description

Returns c's original Level from card data, or 0 for Xyz Monsters, Link Monsters, and cards marked with STATUS_NO_LEVEL.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3464`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3464)
- [`Define/def.lua:229`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L229)
