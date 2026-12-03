# Effect.SetOwnerPlayer

## Signature

```lua
Effect.SetOwnerPlayer(Effect e, int player) -> void
```

## Description

Sets e's owner player to player.
Only player values 0 and 1 are accepted; any other value leaves the effect unchanged.

## Parameters

- `e` `Effect`
- `player` `int`

## Source

- [`libeffect.cpp:633`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libeffect.cpp#L633)
- [`Define/def.lua:3668`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3668)
