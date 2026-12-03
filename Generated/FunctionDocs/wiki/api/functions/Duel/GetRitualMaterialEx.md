# Duel.GetRitualMaterialEx

## Signature

```lua
Duel.GetRitualMaterialEx(int player) -> Group
```

## Description

Returns an extended Ritual Material pool, including monsters without a Level.
Local Drytron-style scripts use this when the Ritual procedure compares something other than ordinary Levels, such as an ATK-based value.
After collecting the group, still apply the script's own race, card text, and Ritual Monster material checks.

## Parameters

- `player` `int`

## Returns

- `Group`

## Source

- [`libduel.cpp:5002`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5002)
- [`Define/def.lua:3010`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3010)
