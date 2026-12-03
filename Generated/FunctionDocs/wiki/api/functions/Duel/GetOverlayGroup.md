# Duel.GetOverlayGroup

## Signature

```lua
Duel.GetOverlayGroup(int player, int s, int o) -> Group|nil
```

## Description

Returns the Xyz Materials attached to cards in player-relative locations s and o.

## Parameters

- `player` `int`
- `s` `int`
- `o` `int`

## Returns

- `Group|nil` - Overlay group, or nil if player is invalid.

## Source

- [`libduel.cpp:5019`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5019)
- [`Define/def.lua:3128`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3128)
