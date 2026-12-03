# Card.GetAttributeInGrave

## Signature

```lua
Card.GetAttributeInGrave(Card c, [int player]) -> int
```

## Description

Returns the Attribute c is treated as having in the GY for player, defaulting to the current reason player.

## Parameters

- `c` `Card`
- `player` `int` optional - default: current reason player

## Returns

- `int`

## Source

- [`libcard.cpp:3489`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3489)
- [`Define/def.lua:374`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L374)
