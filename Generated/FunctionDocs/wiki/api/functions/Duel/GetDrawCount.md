# Duel.GetDrawCount

## Signature

```lua
Duel.GetDrawCount(int player) -> int|nil
```

## Description

Returns player's current rule draw count for the Draw Phase.

## Parameters

- `player` `int`

## Returns

- `int|nil` - Draw count, or nil if player is invalid.

## Source

- [`libduel.cpp:4855`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4855)
- [`Define/def.lua:1871`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1871)
