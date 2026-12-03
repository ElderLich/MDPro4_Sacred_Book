# Duel.DiscardDeck

## Signature

```lua
Duel.DiscardDeck(int player, int count, int reason) -> int
```

## Description

Sends count cards from the top of player's Deck to the Graveyard for reason, and returns the number actually moved.

## Parameters

- `player` `int`
- `count` `int`
- `reason` `int`

## Returns

- `int`

## Source

- [`libduel.cpp:4914`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4914)
- [`Define/def.lua:2359`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2359)
