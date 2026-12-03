# Card.GetColumnZone

## Signature

```lua
Card.GetColumnZone(Card c, int loc, [int player]) -> int
```

## Description

Returns the zone bitmask for columns overlapping c within loc.
When player is supplied as the opposing perspective, the core swaps the player/opponent halves of the mask.

## Parameters

- `c` `Card`
- `loc` `int`
- `player` `int` optional

## Returns

- `int`

## Source

- [`libcard.cpp:3483`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3483)
- [`Define/def.lua:339`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L339)
