# Duel.GetTurnCount

## Signature

```lua
Duel.GetTurnCount([int player]) -> int
```

## Description

Returns the current turn count.
With no player argument, this returns the duel-wide turn number; with player 0 or 1, it returns that player's personal turn count.

## Parameters

- `player` `int` optional

## Returns

- `int`

## Source

- [`libduel.cpp:4854`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4854)
- [`Define/def.lua:1866`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1866)
