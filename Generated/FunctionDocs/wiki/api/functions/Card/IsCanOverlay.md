# Card.IsCanOverlay

## Signature

```lua
Card.IsCanOverlay(Card c, [int player]) -> bool
```

## Description

Checks whether c can be used as Xyz Material by player.
player defaults to the current reason player. The core rejects Tokens, forbidden cards in invalid states, and cards controlled by the other player that cannot change control.

## Parameters

- `c` `Card`
- `player` `int` optional - default: current reason player

## Returns

- `bool`

## Source

- [`libcard.cpp:3696`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3696)
- [`Define/def.lua:1675`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1675)
