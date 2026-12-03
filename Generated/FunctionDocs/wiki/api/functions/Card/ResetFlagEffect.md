# Card.ResetFlagEffect

## Signature

```lua
Card.ResetFlagEffect(Card c, int code) -> void
```

## Description

Resets all flag effects on c with code.
This clears matching card markers manually; it does not affect player markers registered with Duel.RegisterFlagEffect.

## How To Use It

Use this to clear all card markers with the matching code before their natural reset would remove them.

```lua
c:ResetFlagEffect(id)
```

This is a manual clear for flag effects, not a replacement for choosing the right reset mask when the marker is registered.

## Related Functions

- [Card.RegisterFlagEffect](/api/functions/Card/RegisterFlagEffect)
- [Card.GetFlagEffect](/api/functions/Card/GetFlagEffect)

## Parameters

- `c` `Card` - Card whose matching flag effects are reset.
- `code` `int` - Flag-effect code to clear.

## Source

- [`libcard.cpp:3612`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3612)
- [`Define/def.lua:1128`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1128)
