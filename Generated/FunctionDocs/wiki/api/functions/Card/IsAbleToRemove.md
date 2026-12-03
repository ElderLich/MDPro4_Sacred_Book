# Card.IsAbleToRemove

## Signature

```lua
Card.IsAbleToRemove(Card c, [int player], [int pos], [int reason]) -> bool
```

## Description

Checks whether c can be banished by player in position pos for reason.
player defaults to the current reason player, pos defaults to POS_FACEUP, and reason defaults to REASON_EFFECT.

## Parameters

- `c` `Card`
- `player` `int` optional
- `pos` `int` optional
- `reason` `int` optional

## Returns

- `bool`

## Source

- [`libcard.cpp:3646`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3646)
- [`Define/def.lua:1360`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1360)
