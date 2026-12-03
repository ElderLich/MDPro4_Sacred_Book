# Card.IsDestructable

## Signature

```lua
Card.IsDestructable(Card c, [Effect e]) -> bool
```

## Description

Checks whether c can be destroyed.
Without e, the core only rejects Xyz Materials and cards already in the GY or banished. With e, it checks whether c is affected by e and whether effect-destruction protection applies for the current reason player.

## Parameters

- `c` `Card`
- `e` `Effect` optional

## Returns

- `bool`

## Source

- [`libcard.cpp:3629`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3629)
- [`Define/def.lua:1236`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1236)
