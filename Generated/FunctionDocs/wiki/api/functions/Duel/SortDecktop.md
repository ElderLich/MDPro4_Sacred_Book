# Duel.SortDecktop

## Signature

```lua
Duel.SortDecktop(int sort_player, int target_player, int count) -> void
```

## Description

Lets sort_player reorder the top count cards of target_player's Main Deck.
Both players must be valid and count must be at least 1. If count is larger than the remaining Deck size, the processor only sorts the available top cards.

## Parameters

- `sort_player` `int`
- `target_player` `int`
- `count` `int`

## Source

- [`libduel.cpp:4897`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4897)
- [`Define/def.lua:2223`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2223)
