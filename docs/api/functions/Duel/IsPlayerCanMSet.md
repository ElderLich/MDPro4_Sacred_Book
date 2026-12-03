# Duel.IsPlayerCanMSet

## Signature

```lua
Duel.IsPlayerCanMSet(int player, [int sumtype], [Card scard]) -> bool
```

## Description

Checks whether player can Set monsters at all, or whether player can Set c with summon type sumtype.

## Parameters

- `player` `int`
- `sumtype` `int` optional
- `scard` `Card` optional

## Returns

- `bool`

## Source

- [`libduel.cpp:5052`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5052)
- [`Define/def.lua:3371`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3371)

## Used By

The Standard card-script index contains no direct reference to `Duel.IsPlayerCanMSet`.
