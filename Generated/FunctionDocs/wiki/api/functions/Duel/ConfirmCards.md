# Duel.ConfirmCards

## Signature

```lua
Duel.ConfirmCards(int player, Card|Group targets, [bool skip_panel]) -> void
```

## Description

Reveals a Card or Group to player and waits for the client confirmation.
If skip_panel is true, the client skips the extra confirmation panel when possible.

## Parameters

- `player` `int`
- `targets` `Card|Group`
- `skip_panel` `bool` optional - default: false

## Source

- [`libduel.cpp:4896`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4896)
- [`Define/def.lua:2216`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2216)
