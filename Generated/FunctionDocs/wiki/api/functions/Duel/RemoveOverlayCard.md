# Duel.RemoveOverlayCard

## Signature

```lua
Duel.RemoveOverlayCard(int player, int s, int o, int min, int max, int reason) -> int
```

## Description

Lets player remove between min and max Xyz Materials from the specified own/opponent field locations for reason.
s marks locations on player's own field and o marks locations on the opponent's field, from player's perspective. The return value is the number of materials removed.

## Parameters

- `player` `int`
- `s` `int`
- `o` `int`
- `min` `int`
- `max` `int`
- `reason` `int`

## Returns

- `int`

## Source

- [`libduel.cpp:5022`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5022)
- [`Define/def.lua:3157`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3157)
