# Duel.GetSynchroMaterial

## Signature

```lua
Duel.GetSynchroMaterial(int player, [bool facedown]) -> Group
```

## Description

Gets the group of cards player can use as Synchro Material.
Face-down cards in the Monster Zone are omitted unless facedown is true.

## Parameters

- `player` `int`
- `facedown` `bool` optional - default: false

## Returns

- `Group`

## Source

- [`libduel.cpp:4996`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4996)
- [`Define/def.lua:2947`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2947)
