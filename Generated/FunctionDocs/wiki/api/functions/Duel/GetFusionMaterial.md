# Duel.GetFusionMaterial

## Signature

```lua
Duel.GetFusionMaterial(int player, [int location]) -> Group,Group
```

## Description

Returns two Groups for player: all currently usable Fusion Material candidates, then the base material pool from the requested locations.
location defaults to LOCATION_HAND + LOCATION_MZONE. Extra Fusion Material effects in the Spell & Trap Zone or GY are added to the first returned Group, while the second Group contains only cards from location.

## Parameters

- `player` `int` - Player whose Fusion Material pool is collected.
- `location` `int` optional - Location mask for the base pool; default: LOCATION_HAND + LOCATION_MZONE.

## Returns

- `Group` - All currently usable Fusion Material candidates, including extra Fusion Material effects.
- `Group` - Base material pool from the requested locations only.

## Source

- [`libduel.cpp:5004`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5004)
- [`Define/def.lua:3021`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3021)
