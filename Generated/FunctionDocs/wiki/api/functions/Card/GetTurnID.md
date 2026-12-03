# Card.GetTurnID

## Signature

```lua
Card.GetTurnID(Card c) -> int
```

## Description

Returns c's stored turn ID.
The core updates this value when the card is added to a location, so scripts commonly compare it with Duel.GetTurnCount() for same-turn timing checks.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3531`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3531)
- [`Define/def.lua:605`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L605)
