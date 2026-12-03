# Effect.GetValue

## Signature

```lua
Effect.GetValue(Effect e) -> function|int
```

## Description

Returns e's value field. For function-valued effects this is the stored callback; otherwise it is the stored integer value.

## Parameters

- `e` `Effect`

## Returns

- `function|int`

## Source

- [`libeffect.cpp:647`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libeffect.cpp#L647)
- [`Define/def.lua:3739`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3739)
