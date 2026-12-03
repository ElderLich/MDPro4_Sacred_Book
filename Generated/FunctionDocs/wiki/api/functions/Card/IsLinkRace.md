# Card.IsLinkRace

## Signature

```lua
Card.IsLinkRace(Card c, int race, [int player]) -> bool
```

## Description

Checks whether c's Race while used as Link Material for player contains race. player defaults to the current reason player.

## Parameters

- `c` `Card`
- `race` `int`
- `player` `int` optional - default: current reason player

## Returns

- `bool`

## Source

- [`libcard.cpp:3551`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3551)
- [`Define/def.lua:740`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L740)
