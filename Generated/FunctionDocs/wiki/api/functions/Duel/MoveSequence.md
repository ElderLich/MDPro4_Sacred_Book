# Duel.MoveSequence

## Signature

```lua
Duel.MoveSequence(Card c, int seq) -> void
```

## Description

Moves c to sequence seq within its current controller and location if c is affected by the resolving reason effect.
The core raises EVENT_MOVE for the moved card and returns no Lua values.

## Parameters

- `c` `Card`
- `seq` `int`

## Source

- [`libduel.cpp:4888`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4888)
- [`Define/def.lua:2175`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2175)
