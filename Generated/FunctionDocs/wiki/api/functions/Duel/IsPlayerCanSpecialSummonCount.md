# Duel.IsPlayerCanSpecialSummonCount

## Signature

```lua
Duel.IsPlayerCanSpecialSummonCount(int player, int count) -> bool
```

## Description

Checks whether player can perform count Special Summons under the current remaining Special Summon-count limits.
The core checks EFFECT_LEFT_SPSUMMON_COUNT effects and the player's Special Summon counter.

## Parameters

- `player` `int`
- `count` `int`

## Returns

- `bool`

## Source

- [`libduel.cpp:5057`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5057)
- [`Define/def.lua:3417`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3417)
