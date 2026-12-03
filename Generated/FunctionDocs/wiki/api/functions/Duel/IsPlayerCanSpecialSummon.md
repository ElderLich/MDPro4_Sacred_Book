# Duel.IsPlayerCanSpecialSummon

## Signature

```lua
Duel.IsPlayerCanSpecialSummon(int player, [int sumtype], [int sumpos], [int target_player], [Card c]) -> bool
```

## Description

With only player, checks whether player is allowed to perform a Special Summon and still has Special Summon count available.
With the optional card-specific arguments, checks whether player can Special Summon c to target_player in sumpos with sumtype, using the current reason effect.

## Parameters

- `player` `int`
- `sumtype` `int` optional
- `sumpos` `int` optional
- `target_player` `int` optional
- `c` `Card` optional

## Returns

- `bool`

## Source

- [`libduel.cpp:5054`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5054)
- [`Define/def.lua:3387`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3387)
