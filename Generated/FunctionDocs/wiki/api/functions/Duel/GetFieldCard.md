# Duel.GetFieldCard

## Signature

```lua
Duel.GetFieldCard(int player, int location, int sequence) -> Card|nil
```

## Description

Returns the card at player, location, and sequence, or nil if that slot is empty or invalid.
The binding also returns nil while the card at that slot is in Summoning or Special Summon step status. Field Zone sequence 0 maps to the Field Zone, and Pendulum Zone sequences 0 and 1 only return cards currently marked as Pendulum Zone cards.

## Parameters

- `player` `int`
- `location` `int`
- `sequence` `int`

## Returns

- `Card|nil`

## Source

- [`libduel.cpp:4947`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4947)
- [`Define/def.lua:2567`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2567)
