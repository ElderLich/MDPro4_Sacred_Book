# Duel.CreateToken

## Signature

```lua
Duel.CreateToken(int player, int code) -> Card|false
```

## Description

Creates a Token card with card code code for player and returns it.
The returned Token is not placed on the field automatically; scripts normally pass it to Duel.SpecialSummon or another operation afterwards.

## Parameters

- `player` `int`
- `code` `int`

## Returns

- `Card|false`

## Source

- [`libduel.cpp:4876`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4876)
- [`Define/def.lua:2052`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2052)
