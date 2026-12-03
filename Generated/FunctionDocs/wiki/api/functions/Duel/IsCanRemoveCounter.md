# Duel.IsCanRemoveCounter

## Signature

```lua
Duel.IsCanRemoveCounter(int player, int s, int o, int countertype, int count, int reason) -> bool
```

## Description

Checks whether player can remove count counters of countertype for reason from the selected field locations.
s marks locations on player's own field and o marks locations on the opponent's field, from player's perspective.

## Parameters

- `player` `int`
- `s` `int`
- `o` `int`
- `countertype` `int`
- `count` `int`
- `reason` `int`

## Returns

- `bool`

## Source

- [`libduel.cpp:4882`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4882)
- [`Define/def.lua:2115`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2115)
