# Card.GetRank

## Signature

```lua
Card.GetRank(Card c) -> int
```

## Description

Returns c's current Rank.
Non-Xyz cards return 0. Xyz Monsters outside the Monster Zone return their original Rank; in the Monster Zone, Rank-changing effects are applied and the result is at least 1.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3460`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3460)
- [`Define/def.lua:205`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L205)
