# Duel.Hint

## Signature

```lua
Duel.Hint(int hint_type, int player, int desc) -> void
```

## Description

Sends a hint message of hint_type to player using desc as the message id.
For HINT_SELECTMSG, desc is also stored as that player's last selection hint. HINT_OPSELECTED is displayed to the other player.

## Parameters

- `hint_type` `int`
- `player` `int`
- `desc` `int`

## Source

- [`libduel.cpp:5023`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5023)
- [`Define/def.lua:3163`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3163)
