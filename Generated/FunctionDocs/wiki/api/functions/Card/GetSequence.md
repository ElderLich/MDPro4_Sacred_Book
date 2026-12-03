# Card.GetSequence

## Signature

```lua
Card.GetSequence(Card c) -> int
```

## Description

Returns c's sequence within its current location.
For field zones, Main Monster Zones and Spell & Trap Zones use 0-4 from left to right, the Field Zone uses 5, and Pendulum Zones use 6-7.
For other locations, sequence is the card's position in that location, starting from 0.

## Parameters

- `c` `Card` - Card whose current sequence is returned.

## Returns

- `int` - Sequence in c's current location.

## Source

- [`libcard.cpp:3523`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3523)
- [`Define/def.lua:547`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L547)
