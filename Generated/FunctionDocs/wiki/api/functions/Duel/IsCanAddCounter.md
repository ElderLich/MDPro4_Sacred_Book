# Duel.IsCanAddCounter

## Signature

```lua
Duel.IsCanAddCounter(int player, [int countertype], [int count], [Card c]) -> bool
```

## Description

With only player, checks whether player is not forbidden from placing counters.
With countertype, count, and c, checks player-wide counter placement restrictions for that card target. It does not replace Card.IsCanAddCounter; use the Card check when you need to confirm the card's permit, face-up state, location, and counter limit.

## Parameters

- `player` `int` - Player attempting to place counters.
- `countertype` `int` optional - Counter type to test when the card-target overload is used.
- `count` `int` optional - Number of counters to test when the card-target overload is used.
- `c` `Card` optional - Card target passed to player-level counter-placement restriction effects.

## Returns

- `bool` - true when the player-level placement check passes; this does not by itself prove c can hold or receive the counters.

## Source

- [`libduel.cpp:4880`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4880)
- [`Define/def.lua:2093`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2093)
