# Duel.TossDice

## Signature

```lua
Duel.TossDice(int player, int count1, [int count2]) -> int,...?
```

## Description

Tosses count1 dice for player and, when count2 is supplied, count2 dice for the opponent.
Valid dice results are integers from 1 to 6. Normal script use should keep count1 + count2 at 5 or less; the core rejects count1 &lt;= 0 and count2 &lt; 0.

## Parameters

- `player` `int`
- `count1` `int`
- `count2` `int` optional - default: 0

## Returns

- `int` - First die result.
- `...?` - Additional die results.

## Source

- [`libduel.cpp:5041`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5041)
- [`Define/def.lua:3296`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3296)
