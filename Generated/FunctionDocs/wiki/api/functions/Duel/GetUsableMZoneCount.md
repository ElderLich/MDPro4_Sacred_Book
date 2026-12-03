# Duel.GetUsableMZoneCount

## Signature

```lua
Duel.GetUsableMZoneCount(int player, [int use_player]) -> int|nil
```

## Description

Returns how many Monster Zones player can use for a monster entering the field.
use_player defaults to the current reason player and is used for zone-limit checks involving the acting player.

## Parameters

- `player` `int`
- `use_player` `int` optional - default: current reason player

## Returns

- `int|nil` - Usable Monster Zone count, or nil if player is invalid.

## Source

- [`libduel.cpp:4943`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4943)
- [`Define/def.lua:2540`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2540)
