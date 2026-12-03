# Duel.SetChainLimitTillChainEnd

## Signature

```lua
Duel.SetChainLimitTillChainEnd(function f) -> void
```

## Description

Registers a chain-limit callback that persists until the current chain ends.

## Parameters

- `f` `function` - callback: f(e, chain_player, activating_player)

## Source

- [`libduel.cpp:4892`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4892)
- [`Define/def.lua:2195`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2195)
