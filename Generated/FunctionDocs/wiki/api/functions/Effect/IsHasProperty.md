# Effect.IsHasProperty

## Signature

```lua
Effect.IsHasProperty(Effect e, int prop1, [int prop2]) -> bool
```

## Description

Checks whether e contains the requested effect property flags.
prop1 is checked against the first property word and optional prop2 against the second property word. Passing 0 for a word makes that word pass.

## Parameters

- `e` `Effect` - Effect whose property words are checked.
- `prop1` `int` - Mask checked against the first property word. Use 0 to ignore this word.
- `prop2` `int` optional - Mask checked against the second property word. Omitted or 0 means this word passes.

## Returns

- `bool` - True when every nonzero requested property mask is present on e.

## Source

- [`libeffect.cpp:653`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libeffect.cpp#L653)
- [`Define/def.lua:3774`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3774)
