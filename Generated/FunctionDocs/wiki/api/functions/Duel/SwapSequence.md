# Duel.SwapSequence

## Signature

```lua
Duel.SwapSequence(Card c1, Card c2) -> void
```

## Description

Swaps the Monster Zone sequences of c1 and c2 when both are controlled by the same player, both are affected by the current reason effect, and both are in the Monster Zone.
The core raises move events for the swapped cards when the swap occurs.

## Parameters

- `c1` `Card`
- `c2` `Card`

## Source

- [`libduel.cpp:4889`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4889)
- [`Define/def.lua:2180`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2180)
