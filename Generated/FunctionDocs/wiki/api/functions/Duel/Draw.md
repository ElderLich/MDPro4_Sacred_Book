# Duel.Draw

## Signature

```lua
Duel.Draw(int player, int count, int reason) -> int
```

## Description

Makes player draw up to count cards for reason and returns the number actually drawn.
When reason includes REASON_RULE, effects that prevent drawing are ignored.

## Parameters

- `player` `int`
- `count` `int`
- `reason` `int`

## Returns

- `int`

## Source

- [`libduel.cpp:4904`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4904)
- [`Define/def.lua:2283`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2283)
