# Duel.GetRitualMaterial

## Signature

```lua
Duel.GetRitualMaterial(int player) -> Group
```

## Description

Returns the cards player can use as basic Ritual Material.
The group includes cards in the hand or field that can be Tributed, plus Ritual-material exceptions such as suitable cards in the Graveyard.
This is only the starting pool. After a Ritual Monster is chosen, filter the group with Card.IsCanBeRitualMaterial and then perform the exact or greater-or-equal material total check.

## Parameters

- `player` `int`

## Returns

- `Group`

## Source

- [`libduel.cpp:5001`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5001)
- [`Define/def.lua:3005`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3005)
