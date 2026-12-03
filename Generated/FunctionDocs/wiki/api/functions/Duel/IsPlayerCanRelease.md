# Duel.IsPlayerCanRelease

## Signature

```lua
Duel.IsPlayerCanRelease(int player, [Card c], [int reason]) -> bool
```

## Description

Checks whether player can release cards at all, or whether player can release c for reason.
When c is supplied and reason is omitted, the core uses REASON_COST.

## Parameters

- `player` `int`
- `c` `Card` optional
- `reason` `int` optional - default: REASON_COST

## Returns

- `bool`

## Source

- [`libduel.cpp:5058`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5058)
- [`Define/def.lua:3424`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3424)
