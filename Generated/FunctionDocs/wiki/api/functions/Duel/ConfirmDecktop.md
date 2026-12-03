# Duel.ConfirmDecktop

## Signature

```lua
Duel.ConfirmDecktop(int player, int count) -> void
```

## Description

Reveals up to count cards from the top of player's Main Deck to the client.
count is clamped to the remaining Deck size. The function yields for the reveal wait and returns no Lua values.

## Parameters

- `player` `int`
- `count` `int`

## Source

- [`libduel.cpp:4894`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4894)
- [`Define/def.lua:2205`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2205)
