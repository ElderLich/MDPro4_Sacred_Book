# Duel.GetCounter

## Signature

```lua
Duel.GetCounter(int player, int s, int o, int countertype) -> int|nil
```

## Description

Returns the total number of countertype counters in player-relative locations s and o.

## Parameters

- `player` `int`
- `s` `int`
- `o` `int`
- `countertype` `int`

## Returns

- `int|nil` - Counter count, or nil if player is invalid.

## Source

- [`libduel.cpp:4883`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4883)
- [`Define/def.lua:2124`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2124)
