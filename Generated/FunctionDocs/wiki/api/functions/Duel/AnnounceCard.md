# Duel.AnnounceCard

## Signature

```lua
Duel.AnnounceCard(int player, [int opcode1], [... int]) -> int
```

## Description

Lets player declare a card code matching the optional opcode/filter expression and returns the selected code.

## Parameters

- `player` `int`
- `opcode1` `int` optional
- `...` `int` optional

## Returns

- `int`

## Source

- [`libduel.cpp:5036`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5036)
- [`Define/def.lua:3261`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3261)
