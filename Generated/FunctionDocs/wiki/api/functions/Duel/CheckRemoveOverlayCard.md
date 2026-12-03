# Duel.CheckRemoveOverlayCard

## Signature

```lua
Duel.CheckRemoveOverlayCard(int player, int s, int o, int count, int reason) -> bool
```

## Description

Checks whether player can remove at least count Xyz Materials from the specified own/opponent field locations for reason.
s marks locations on player's own field and o marks locations on the opponent's field, from player's perspective. Applicable replacement effects can satisfy the check.

## Parameters

- `player` `int`
- `s` `int`
- `o` `int`
- `count` `int`
- `reason` `int`

## Returns

- `bool`

## Source

- [`libduel.cpp:5021`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5021)
- [`Define/def.lua:3146`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3146)
