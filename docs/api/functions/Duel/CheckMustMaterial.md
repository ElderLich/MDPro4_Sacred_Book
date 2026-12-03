# Duel.CheckMustMaterial

## Signature

```lua
Duel.CheckMustMaterial(int player, Group|Card cards, int ecode) -> bool
```

## Description

Checks whether the card group satisfies mandatory material requirements.

## Parameters

- `player` `int`
- `cards` `Group|Card`
- `ecode` `int` - for example, EFFECT_MUST_BE_FMATERIAL

## Returns

- `bool`

## Source

- [`libduel.cpp:4992`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4992)
- [`Define/def.lua:2922`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2922)

## Used By

The Standard card-script index contains no direct reference to `Duel.CheckMustMaterial`.
