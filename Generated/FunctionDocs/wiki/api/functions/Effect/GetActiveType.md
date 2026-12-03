# Effect.GetActiveType

## Signature

```lua
Effect.GetActiveType(Effect e) -> int
```

## Description

Returns the active effect type, such as monster, Spell, or Trap. This can differ from the type of the card that activated the effect, such as Pendulum effects being treated as Spell effects.

## Parameters

- `e` `Effect`

## Returns

- `int`

## Source

- [`libeffect.cpp:649`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libeffect.cpp#L649)
- [`Define/def.lua:3750`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3750)
