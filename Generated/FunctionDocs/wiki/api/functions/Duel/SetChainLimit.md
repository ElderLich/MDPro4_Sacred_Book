# Duel.SetChainLimit

## Signature

```lua
Duel.SetChainLimit(function f) -> void
```

## Description

Registers a temporary chain-limit callback for the current Chain window.
The callback is stored with the current reason player and is later called as f(e, chain_player, activating_player). If it returns false, that effect cannot be chained.

## Parameters

- `f` `function`

## Source

- [`libduel.cpp:4891`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4891)
- [`Define/def.lua:2191`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2191)
