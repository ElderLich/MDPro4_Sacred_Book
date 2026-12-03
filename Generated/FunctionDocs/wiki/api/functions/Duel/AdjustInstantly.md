# Duel.AdjustInstantly

## Signature

```lua
Duel.AdjustInstantly([Card c]) -> void
```

## Description

Runs immediate field adjustment.
When c is supplied, the core refreshes disable relations for cards related to c before adjusting the field.

## Parameters

- `c` `Card` optional

## Source

- [`libduel.cpp:4967`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4967)
- [`Define/def.lua:2688`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2688)
