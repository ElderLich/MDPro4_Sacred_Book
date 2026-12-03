# Duel.SetFlagEffectLabel

## Signature

```lua
Duel.SetFlagEffectLabel(int player, int code, int label) -> bool|nil
```

## Description

Sets the first matching player flag effect's label to label and returns whether one was found.

## Parameters

- `player` `int` - Player whose matching flag effect is updated.
- `code` `int` - Flag-effect code to find.
- `label` `int` - New integer label stored on the first matching player flag effect.

## Returns

- `bool|nil` - True if a matching flag effect was updated; false if none exists; nil if player is invalid.

## Source

- [`libduel.cpp:4860`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4860)
- [`Define/def.lua:1906`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1906)
