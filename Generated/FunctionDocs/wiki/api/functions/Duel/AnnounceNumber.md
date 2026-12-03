# Duel.AnnounceNumber

## Signature

```lua
Duel.AnnounceNumber(int player, int number1, [int number2], [... int]) -> int,int
```

## Description

Lets player choose one of the supplied numbers.
Returns the selected number and the core's 0-based option index for that number.

## Parameters

- `player` `int`
- `number1` `int`
- `number2` `int` optional
- `...` `int` optional

## Returns

- `int` - Selected number.
- `int` - 0-based option index selected by the core.

## Source

- [`libduel.cpp:5038`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5038)
- [`Define/def.lua:3276`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3276)
