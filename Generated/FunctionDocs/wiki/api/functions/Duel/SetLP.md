# Duel.SetLP

## Signature

```lua
Duel.SetLP(int player, int lp) -> void
```

## Description

Sets player's LP to lp, clamping negative lp values to 0, and sends the LP update message.

## Parameters

- `player` `int`
- `lp` `int`

## Source

- [`libduel.cpp:4851`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4851)
- [`Define/def.lua:1852`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1852)
