# Duel.SelectEffectYesNo

## Signature

```lua
Duel.SelectEffectYesNo(int player, Card c, [int desc]) -> bool
```

## Description

Asks player whether to use c's effect with description id desc, defaulting to 95.

## Parameters

- `player` `int`
- `c` `Card`
- `desc` `int` optional - default: 95

## Returns

- `bool`

## Source

- [`libduel.cpp:5026`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5026)
- [`Define/def.lua:3179`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3179)
