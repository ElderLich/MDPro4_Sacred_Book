# Duel.Readjust

## Signature

```lua
Duel.Readjust() -> void
```

## Description

Requests a field readjust for the current reason effect's handler.
If the same handler requests readjustment more than three times in the current tracking map, the core sends it to the Graveyard by rule instead.

## Source

- [`libduel.cpp:4966`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4966)
- [`Define/def.lua:2684`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2684)
