# Effect.IsActivatable

## Signature

```lua
Effect.IsActivatable(Effect e, int player, [bool neglect_loc], [bool neglect_target]) -> bool
```

## Description

Checks whether e can currently be activated by player, with optional booleans to ignore location and target checks.

## Parameters

- `e` `Effect`
- `player` `int`
- `neglect_loc` `bool` optional
- `neglect_target` `bool` optional

## Returns

- `bool`

## Source

- [`libeffect.cpp:657`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libeffect.cpp#L657)
- [`Define/def.lua:3801`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3801)
