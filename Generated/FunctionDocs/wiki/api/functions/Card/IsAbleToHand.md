# Card.IsAbleToHand

## Signature

```lua
Card.IsAbleToHand(Card c, [int player]) -> bool
```

## Description

Checks whether c can be returned or added to the hand by the current reason player.
An optional player argument can be passed when a specific player is performing the action.

## Parameters

- `c` `Card`
- `player` `int` optional - default: reason player

## Returns

- `bool`

## Source

- [`libcard.cpp:3642`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3642)
- [`Define/def.lua:1336`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1336)
