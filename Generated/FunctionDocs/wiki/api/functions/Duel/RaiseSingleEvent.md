# Duel.RaiseSingleEvent

## Signature

```lua
Duel.RaiseSingleEvent(Card ec, int code, Effect|nil re, int r, int rp, int ep, int ev) -> void
```

## Description

Raises a single-card event for ec with code, re, r, rp, ep, and ev, then processes single-card events.

## Parameters

- `ec` `Card`
- `code` `int`
- `re` `Effect|nil`
- `r` `int`
- `rp` `int`
- `ep` `int`
- `ev` `int`

## Source

- [`libduel.cpp:4900`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4900)
- [`Define/def.lua:2256`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2256)
