# Duel.AnnounceLevel

## Signature

```lua
Duel.AnnounceLevel(int player, [int min], [int max], [int excluded_level1], [... int]) -> int|nil,int|nil
```

## Description

Lets player declare a Level and returns the declared Level plus the zero-based option index.
min and max default to 1 and 12 and are swapped if min is greater than max. Extra level arguments are excluded from the options; if no Levels remain, the binding returns no value.

## Parameters

- `player` `int`
- `min` `int` optional - default: 1
- `max` `int` optional - default: 12
- `excluded_level1` `int` optional
- `...` `int` optional

## Returns

- `int|nil` - Declared Level.
- `int|nil` - Zero-based option index.

## Source

- [`libduel.cpp:5035`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5035)
- [`Define/def.lua:3254`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3254)
