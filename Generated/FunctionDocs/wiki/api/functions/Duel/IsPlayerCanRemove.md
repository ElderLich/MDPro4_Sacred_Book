# Duel.IsPlayerCanRemove

## Signature

```lua
Duel.IsPlayerCanRemove(int player, [Card c], [int reason]) -> bool
```

## Description

With only player, checks whether player is not forbidden from banishing.
With c, checks whether player can banish c for reason; reason defaults to REASON_EFFECT.

## Parameters

- `player` `int`
- `c` `Card` optional
- `reason` `int` optional - default: REASON_EFFECT

## Returns

- `bool`

## Source

- [`libduel.cpp:5059`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5059)
- [`Define/def.lua:3431`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3431)
