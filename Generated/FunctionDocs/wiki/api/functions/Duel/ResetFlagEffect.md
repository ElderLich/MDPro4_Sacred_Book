# Duel.ResetFlagEffect

## Signature

```lua
Duel.ResetFlagEffect(int player, int code) -> void
```

## Description

Resets all player flag effects with code for player.
This clears matching player markers manually; card markers use Card.ResetFlagEffect.

## How To Use It

Use this to manually clear all matching player markers.

```lua
Duel.ResetFlagEffect(tp,id)
```

This only removes player flag effects for the requested player and code. Card markers use `Card.ResetFlagEffect`.

## Related Functions

- [Duel.RegisterFlagEffect](/api/functions/Duel/RegisterFlagEffect)
- [Duel.GetFlagEffect](/api/functions/Duel/GetFlagEffect)

## Parameters

- `player` `int` - Player whose matching flag effects are reset.
- `code` `int` - Flag-effect code to clear.

## Source

- [`libduel.cpp:4859`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4859)
- [`Define/def.lua:1899`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1899)
