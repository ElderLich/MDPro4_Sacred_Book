# Duel.GetLinkedZone

## Signature

```lua
Duel.GetLinkedZone(int player) -> int
```

## Description

Returns the zone bitmask currently pointed to by Link Markers from player's perspective.
Use bit operations to test individual zones. For one Link Monster's markers, use Card.GetLinkedZone.

## Parameters

- `player` `int` - Perspective player for the returned zone mask.

## Returns

- `int` - Linked-zone bitmask from player's perspective.

## Source

- [`libduel.cpp:4946`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4946)
- [`Define/def.lua:2559`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2559)
