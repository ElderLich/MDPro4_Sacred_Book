# Duel.TossCoin

## Signature

```lua
Duel.TossCoin(int player, int count) -> int,...?
```

## Description

Tosses count coins for player and returns one integer result per toss.
Results are 0 or 1. Normal script use passes a positive count up to MAX_COIN_COUNT; the binding rejects 0 and values below -1, and clamps large positive counts to the core maximum.

## Parameters

- `player` `int`
- `count` `int`

## Returns

- `int` - First coin result, 0 or 1.
- `...?` - Additional coin results.

## Source

- [`libduel.cpp:5040`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5040)
- [`Define/def.lua:3288`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3288)
