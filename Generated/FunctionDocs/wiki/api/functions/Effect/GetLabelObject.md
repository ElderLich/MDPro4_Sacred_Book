# Effect.GetLabelObject

## Signature

```lua
Effect.GetLabelObject(Effect e) -> Card|Group|Effect
```

## Description

Returns e's stored label object, or nil if none is stored or the object is no longer valid.

## Parameters

- `e` `Effect`

## Returns

- `Card|Group|Effect`

## Source

- [`libeffect.cpp:639`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libeffect.cpp#L639)
- [`Define/def.lua:3699`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3699)
