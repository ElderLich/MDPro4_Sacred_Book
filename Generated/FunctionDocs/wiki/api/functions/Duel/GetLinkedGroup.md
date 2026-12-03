# Duel.GetLinkedGroup

## Signature

```lua
Duel.GetLinkedGroup(int player, int s, int o) -> Group|nil
```

## Description

Returns a Group of cards in player-relative locations s and o that are linked.
Use the Card.GetLinkedGroup method when checking one Link Monster; use this Duel helper for field-wide location-mask checks.

## Parameters

- `player` `int` - Perspective player.
- `s` `int` - Location mask on player's side.
- `o` `int` - Location mask on the opponent's side from player's perspective.

## Returns

- `Group|nil` - Linked cards, or nil if player is invalid.

## Source

- [`libduel.cpp:4944`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4944)
- [`Define/def.lua:2547`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2547)
