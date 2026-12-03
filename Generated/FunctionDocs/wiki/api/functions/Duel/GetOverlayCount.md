# Duel.GetOverlayCount

## Signature

```lua
Duel.GetOverlayCount(int player, int s, int o) -> int|nil
```

## Description

Returns the number of Xyz Materials attached to cards in player-relative locations s and o.

## Parameters

- `player` `int`
- `s` `int`
- `o` `int`

## Returns

- `int|nil` - Overlay count, or nil if player is invalid.

## Source

- [`libduel.cpp:5020`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5020)
- [`Define/def.lua:3136`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3136)
