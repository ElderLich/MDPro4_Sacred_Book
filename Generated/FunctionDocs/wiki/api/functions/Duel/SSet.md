# Duel.SSet

## Signature

```lua
Duel.SSet(int player, Card|Group targets, [int target_player], [bool confirm]) -> int
```

## Description

Makes player Set targets to target_player's Spell & Trap Zone. If targets is a Group, returns the number of cards successfully Set.

## Parameters

- `player` `int`
- `targets` `Card|Group`
- `target_player` `int` optional - default: player
- `confirm` `bool` optional - default: true

## Returns

- `int`

## Source

- [`libduel.cpp:4875`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4875)
- [`Define/def.lua:2046`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2046)
