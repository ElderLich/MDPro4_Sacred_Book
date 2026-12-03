# Duel.RaiseEvent

## Signature

```lua
Duel.RaiseEvent(Card|Group eg, int code, Effect|nil re, int r, int rp, int ep, int ev) -> void
```

## Description

Raises event code for a Card or Group with the supplied effect, reason, reason player, event player, and event value.
The core processes instant events after raising the event and yields without returning Lua values.

## Parameters

- `eg` `Card|Group`
- `code` `int`
- `re` `Effect|nil`
- `r` `int`
- `rp` `int`
- `ep` `int`
- `ev` `int`

## Source

- [`libduel.cpp:4899`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4899)
- [`Define/def.lua:2246`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2246)
