# Duel.DisableShuffleCheck

## Signature

```lua
Duel.DisableShuffleCheck([bool disable]) -> void
```

## Description

Disables the automatic shuffle check for the next Deck or hand operation.
Use this before operations that intentionally preserve Deck order or hand order.

## Parameters

- `disable` `bool` optional - default: true

## Source

- [`libduel.cpp:4916`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4916)
- [`Define/def.lua:2380`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2380)
