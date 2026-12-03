# Card.IsAbleToRemoveAsCost

## Signature

```lua
Card.IsAbleToRemoveAsCost(Card c, [int pos]) -> bool
```

## Description

Checks whether c can be banished as a cost by the current reason player.
pos controls the banished position and defaults to POS_FACEUP.

## Parameters

- `c` `Card`
- `pos` `int` optional - default: POS_FACEUP

## Returns

- `bool`

## Source

- [`libcard.cpp:3652`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3652)
- [`Define/def.lua:1394`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1394)
